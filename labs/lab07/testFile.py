import pytest
from Tea import Tea
from CustomTea import CustomTea
from SpecialtyTea import SpecialtyTea
from TeaOrder import TeaOrder
from OrderQueue import OrderQueue, QueueEmptyException


# ---------- Tea ----------

def test_tea_constructor():
    t = Tea("M")
    assert t.getSize() == "M"
    assert t.getPrice() == 0.0

def test_tea_setters():
    t = Tea("S")
    t.setSize("L")
    t.setPrice(5.5)
    assert t.getSize() == "L"
    assert t.getPrice() == 5.5


# ---------- CustomTea ----------

def test_custom_tea_base_prices():
    assert CustomTea("S", "Black").getPrice() == 10.00
    assert CustomTea("M", "Black").getPrice() == 15.00
    assert CustomTea("L", "Black").getPrice() == 20.00

def test_custom_tea_inherits_tea():
    ct = CustomTea("M", "Green")
    assert ct.getSize() == "M"
    ct.setSize("L")
    assert ct.getSize() == "L"
    ct.setPrice(99.0)
    assert ct.getPrice() == 99.0

def test_custom_tea_base_getter_setter():
    ct = CustomTea("S", "Black")
    assert ct.getBase() == "Black"
    ct.setBase("White")
    assert ct.getBase() == "White"

def test_custom_tea_flavor_prices():
    s = CustomTea("S", "Black")
    m = CustomTea("M", "Black")
    l = CustomTea("L", "Black")
    for t in (s, m, l):
        t.addFlavor("peach")
        t.addFlavor("rose")
    assert s.getPrice() == pytest.approx(10.50)
    assert m.getPrice() == pytest.approx(16.00)
    assert l.getPrice() == pytest.approx(21.50)

def test_custom_tea_details_no_flavors():
    cp1 = CustomTea("S", "Oolong")
    assert cp1.getTeaDetails() == \
        "CUSTOM TEA\nSize: S\nBase: Oolong\nFlavors:\nPrice: $10.00\n"

def test_custom_tea_details_with_flavors():
    cp1 = CustomTea("L", "Green")
    cp1.addFlavor("peach")
    cp1.addFlavor("jasmine")
    assert cp1.getTeaDetails() == \
        "CUSTOM TEA\nSize: L\nBase: Green\nFlavors:\n\t+ peach\n\t+ jasmine\nPrice: $21.50\n"

def test_custom_tea_details_after_set_base():
    ct = CustomTea("M", "Black")
    ct.setBase("White")
    ct.addFlavor("lavender")
    assert ct.getTeaDetails() == \
        "CUSTOM TEA\nSize: M\nBase: White\nFlavors:\n\t+ lavender\nPrice: $15.50\n"


# ---------- SpecialtyTea ----------

def test_specialty_tea_prices():
    assert SpecialtyTea("S", "Chai").getPrice() == 12.00
    assert SpecialtyTea("M", "Chai").getPrice() == 16.00
    assert SpecialtyTea("L", "Chai").getPrice() == 20.00

def test_specialty_tea_inherits_tea():
    st = SpecialtyTea("L", "Chai")
    assert st.getSize() == "L"
    st.setSize("S")
    assert st.getSize() == "S"
    st.setPrice(1.0)
    assert st.getPrice() == 1.0

def test_specialty_tea_details():
    sp1 = SpecialtyTea("S", "Earl Grey")
    assert sp1.getTeaDetails() == \
        "SPECIALTY TEA\nSize: S\nName: Earl Grey\nPrice: $12.00\n"

def test_specialty_tea_details_large():
    sp = SpecialtyTea("L", "Matcha")
    assert sp.getTeaDetails() == \
        "SPECIALTY TEA\nSize: L\nName: Matcha\nPrice: $20.00\n"


# ---------- TeaOrder ----------

def test_tea_order_empty():
    order = TeaOrder(100)
    assert order.getOrderDescription() == \
        "******\nShipping Distance: 100 miles\nTOTAL ORDER PRICE: $0.00\n******\n"

def test_tea_order_description():
    ct1 = CustomTea("S", "Black")
    ct1.addFlavor("rose")
    ct1.addFlavor("cardamom")
    st1 = SpecialtyTea("M", "Matcha")
    order = TeaOrder(400)
    order.addTea(ct1)
    order.addTea(st1)
    assert order.getOrderDescription() == \
        "******\n\
Shipping Distance: 400 miles\n\
CUSTOM TEA\n\
Size: S\n\
Base: Black\n\
Flavors:\n\
\t+ rose\n\
\t+ cardamom\n\
Price: $10.50\n\
\n\
----\n\
SPECIALTY TEA\n\
Size: M\n\
Name: Matcha\n\
Price: $16.00\n\
\n\
----\n\
TOTAL ORDER PRICE: $26.50\n\
******\n"

def test_tea_order_keeps_insert_order():
    order = TeaOrder(50)
    order.addTea(SpecialtyTea("L", "Chai"))
    order.addTea(CustomTea("M", "Green"))
    desc = order.getOrderDescription()
    assert desc.index("SPECIALTY TEA") < desc.index("CUSTOM TEA")
    assert "TOTAL ORDER PRICE: $35.00\n" in desc


# ---------- OrderQueue ----------

def makeOrder(distance):
    order = TeaOrder(distance)
    order.addTea(SpecialtyTea("S", "Earl Grey"))
    return order

def test_queue_constructor():
    q = OrderQueue()
    assert q.heapList == [0]

def test_queue_empty_raises():
    q = OrderQueue()
    with pytest.raises(QueueEmptyException):
        q.processNextOrder()

def test_queue_single():
    q = OrderQueue()
    o = makeOrder(300)
    q.addOrder(o)
    assert q.processNextOrder() == o.getOrderDescription()
    with pytest.raises(QueueEmptyException):
        q.processNextOrder()

def test_queue_max_heap_order():
    q = OrderQueue()
    distances = [400, 50, 1200, 75, 900, 10, 600]
    orders = {d: makeOrder(d) for d in distances}
    for d in distances:
        q.addOrder(orders[d])
    assert q.heapList[1].getDistance() == 1200
    for d in sorted(distances, reverse=True):
        assert q.processNextOrder() == orders[d].getOrderDescription()
    assert q.heapList == [0]

def test_queue_heap_property():
    q = OrderQueue()
    for d in [5, 30, 20, 100, 1, 70, 45, 60]:
        q.addOrder(makeOrder(d))
    h = q.heapList
    for i in range(1, len(h)):
        if 2 * i < len(h):
            assert h[i].getDistance() >= h[2 * i].getDistance()
        if 2 * i + 1 < len(h):
            assert h[i].getDistance() >= h[2 * i + 1].getDistance()

def test_queue_interleaved_add_and_process():
    q = OrderQueue()
    a, b, c, d = makeOrder(100), makeOrder(500), makeOrder(300), makeOrder(800)
    q.addOrder(a)
    q.addOrder(b)
    assert q.processNextOrder() == b.getOrderDescription()
    q.addOrder(c)
    q.addOrder(d)
    assert q.processNextOrder() == d.getOrderDescription()
    assert q.processNextOrder() == c.getOrderDescription()
    assert q.processNextOrder() == a.getOrderDescription()
    with pytest.raises(QueueEmptyException):
        q.processNextOrder()