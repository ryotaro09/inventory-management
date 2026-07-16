"""
Tests for task and purchase-order API endpoints.

Both features use in-memory stores that persist for the lifetime of the imported
app, so tests are kept independent by cleaning up tasks they create and by using
a distinct backlog item id per purchase-order test (backlog "2" is never given a
PO, so it stays a reliable 404 case).
"""
import pytest


class TestTaskEndpoints:
    """Test suite for /api/tasks endpoints."""

    def test_get_all_tasks_returns_list(self, client):
        """Test that listing tasks returns a list."""
        response = client.get("/api/tasks")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_create_task(self, client):
        """Test creating a task returns 201 and starts as pending."""
        response = client.post("/api/tasks", json={
            "title": "Reorder oil filters",
            "priority": "high",
            "dueDate": "2025-10-20",
        })
        assert response.status_code == 201

        task = response.json()
        assert task["title"] == "Reorder oil filters"
        assert task["priority"] == "high"
        assert task["dueDate"] == "2025-10-20"
        assert task["status"] == "pending"
        # API-managed ids must not collide with the frontend's mock ids (1-4).
        assert isinstance(task["id"], int)
        assert task["id"] >= 1000

        # Clean up so the store does not leak into other tests.
        client.delete(f"/api/tasks/{task['id']}")

    def test_create_task_defaults_priority_to_medium(self, client):
        """Test that priority defaults to 'medium' when omitted."""
        response = client.post("/api/tasks", json={
            "title": "No priority given",
            "dueDate": "2025-11-01",
        })
        assert response.status_code == 201
        task = response.json()
        assert task["priority"] == "medium"
        client.delete(f"/api/tasks/{task['id']}")

    def test_create_task_missing_required_field(self, client):
        """Test that a missing required field returns a 422 validation error."""
        response = client.post("/api/tasks", json={"priority": "low"})
        assert response.status_code == 422

    def test_toggle_task(self, client):
        """Test toggling a task flips pending <-> completed."""
        created = client.post("/api/tasks", json={
            "title": "Toggle me",
            "priority": "medium",
            "dueDate": "2025-10-10",
        }).json()
        task_id = created["id"]

        toggled = client.patch(f"/api/tasks/{task_id}")
        assert toggled.status_code == 200
        assert toggled.json()["status"] == "completed"

        toggled_again = client.patch(f"/api/tasks/{task_id}")
        assert toggled_again.json()["status"] == "pending"

        client.delete(f"/api/tasks/{task_id}")

    def test_delete_task(self, client):
        """Test deleting a task removes it from the store."""
        created = client.post("/api/tasks", json={
            "title": "Delete me",
            "priority": "low",
            "dueDate": "2025-10-12",
        }).json()
        task_id = created["id"]

        response = client.delete(f"/api/tasks/{task_id}")
        assert response.status_code == 200

        # A second toggle/delete should now 404 since it is gone.
        assert client.patch(f"/api/tasks/{task_id}").status_code == 404

    def test_toggle_nonexistent_task(self, client):
        """Test toggling a missing task returns 404."""
        response = client.patch("/api/tasks/99999999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_delete_nonexistent_task(self, client):
        """Test deleting a missing task returns 404."""
        response = client.delete("/api/tasks/99999999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()


class TestPurchaseOrderEndpoints:
    """Test suite for /api/purchase-orders endpoints."""

    def test_create_purchase_order(self, client):
        """Test creating a purchase order returns 201 with a generated id."""
        response = client.post("/api/purchase-orders", json={
            "backlog_item_id": "1",
            "supplier_name": "Acme Supply",
            "quantity": 350,
            "unit_cost": 12.5,
            "expected_delivery_date": "2025-11-01",
            "notes": "rush",
        })
        assert response.status_code == 201

        po = response.json()
        assert po["backlog_item_id"] == "1"
        assert po["supplier_name"] == "Acme Supply"
        assert po["quantity"] == 350
        assert abs(po["unit_cost"] - 12.5) < 0.01
        assert po["status"] == "Pending"
        assert po["id"].startswith("PO-")
        # created_date is stamped server-side in ISO YYYY-MM-DD form.
        assert po["created_date"].count("-") == 2

    def test_get_purchase_order_after_create(self, client):
        """Test fetching a PO by backlog item after creating it."""
        client.post("/api/purchase-orders", json={
            "backlog_item_id": "1",
            "supplier_name": "Acme Supply",
            "quantity": 100,
            "unit_cost": 5.0,
            "expected_delivery_date": "2025-11-05",
        })
        response = client.get("/api/purchase-orders/1")
        assert response.status_code == 200
        assert response.json()["backlog_item_id"] == "1"

    def test_get_purchase_order_none_exists(self, client):
        """Test 404 when no PO exists for a backlog item (backlog '2' is never ordered)."""
        response = client.get("/api/purchase-orders/2")
        assert response.status_code == 404
        assert "detail" in response.json()

    def test_create_purchase_order_invalid_backlog(self, client):
        """Test 404 when creating a PO for a nonexistent backlog item."""
        response = client.post("/api/purchase-orders", json={
            "backlog_item_id": "99999",
            "supplier_name": "Nowhere Inc",
            "quantity": 1,
            "unit_cost": 1.0,
            "expected_delivery_date": "2025-11-01",
        })
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_backlog_reflects_purchase_order(self, client):
        """Test that /api/backlog exposes has_purchase_order and purchase_order_id."""
        # Use backlog "3" so this test owns the linkage regardless of test order.
        created = client.post("/api/purchase-orders", json={
            "backlog_item_id": "3",
            "supplier_name": "Bolt Co",
            "quantity": 200,
            "unit_cost": 3.25,
            "expected_delivery_date": "2025-11-10",
        }).json()

        backlog = client.get("/api/backlog").json()
        item = next(b for b in backlog if b["id"] == "3")
        assert item["has_purchase_order"] is True
        assert item["purchase_order_id"] == created["id"]
