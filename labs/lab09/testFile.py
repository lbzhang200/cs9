import pytest
from Event import Event
from CourseCatalogNode import CourseCatalogNode
from CourseCatalog import CourseCatalog


# ---------------- helpers ----------------
def lec():
    return Event("MW", (1000, 1050), "phelps 1160")


def cmpsc9Sections():
    return [
        Event("W", (1400, 1450), "north hall 1109"),
        Event("W", (1500, 1550), "north hall 1109"),
        Event("W", (1600, 1650), "north hall 1109"),
        Event("W", (1700, 1750), "girvetz hall 1112"),
    ]


def build(keys):
    cc = CourseCatalog()
    for dept, cid in keys:
        assert cc.addCourse(dept, cid, f"course {cid}", lec(), [])
    return cc


def heads(s):
    return [line.split(":")[0] for line in s.split("\n") if line and not line.startswith(" ")]


def checkParents(node, parent=None):
    # every node's parent pointer must match the actual tree
    if node is None:
        return True
    assert node.parent is parent
    return checkParents(node.left, node) and checkParents(node.right, node)


#           CMPSC 24
#          /        \
#      CMPSC 9      MATH 4
#      /     \      /    \
#   ART 10  CMPSC 16 MATH 3  PSTAT 120
#                             /
#                         PSTAT 10
KEYS = [("cmpsc", 24), ("cmpsc", 9), ("math", 4), ("art", 10), ("cmpsc", 16),
        ("math", 3), ("pstat", 120), ("pstat", 10)]
SORTED = ["ART 10", "CMPSC 9", "CMPSC 16", "CMPSC 24", "MATH 3", "MATH 4", "PSTAT 10", "PSTAT 120"]


# ---------------- Event / Node (lab08 basics) ----------------
def test_event_basics():
    e1 = Event("TR", (1530, 1645), "td-w 1701")
    assert e1.location == "TD-W 1701"
    assert str(e1) == "TR 15:30 - 16:45, TD-W 1701"
    assert e1 == Event("TR", (1530, 1645), "TD-W 1701")
    assert not (e1 == Event("TR", (1530, 1645), "td-w 1702"))


def test_node_str():
    n = CourseCatalogNode("art", 10, "introduction to painting", Event("TR", (1300, 1550), "arts 2628"), [])
    assert str(n) == "ART 10: INTRODUCTION TO PAINTING\n * Lecture: TR 13:00 - 15:50, ARTS 2628\n"


def test_tree_built_correctly():
    cc = build(KEYS)
    assert heads(cc.inOrder()) == SORTED
    assert checkParents(cc.root)


# ---------------- removeSection ----------------
def test_removeSection_middle():
    cc = CourseCatalog()
    cc.addCourse("cmpsc", 9, "intermediate python", lec(), cmpsc9Sections())
    assert cc.removeSection("CMPSC", 9, Event("W", (1500, 1550), "NORTH HALL 1109")) is True
    assert cc.root.sections == [Event("W", (1400, 1450), "north hall 1109"),
                                Event("W", (1600, 1650), "north hall 1109"),
                                Event("W", (1700, 1750), "girvetz hall 1112")]


def test_removeSection_first_last_and_all():
    cc = CourseCatalog()
    cc.addCourse("cmpsc", 9, "intermediate python", lec(), cmpsc9Sections())
    assert cc.removeSection("cmpsc", 9, Event("W", (1400, 1450), "north hall 1109"))
    assert cc.removeSection("cmpsc", 9, Event("W", (1700, 1750), "girvetz hall 1112"))
    assert len(cc.root.sections) == 2
    assert cc.removeSection("cmpsc", 9, Event("W", (1500, 1550), "north hall 1109"))
    assert cc.removeSection("cmpsc", 9, Event("W", (1600, 1650), "north hall 1109"))
    assert cc.root.sections == []
    assert str(cc.root).count("Section") == 0


def test_removeSection_section_missing():
    cc = CourseCatalog()
    cc.addCourse("cmpsc", 9, "intermediate python", lec(), cmpsc9Sections())
    # close but not equal: different day / time / location
    assert cc.removeSection("cmpsc", 9, Event("M", (1500, 1550), "north hall 1109")) is False
    assert cc.removeSection("cmpsc", 9, Event("W", (1500, 1551), "north hall 1109")) is False
    assert cc.removeSection("cmpsc", 9, Event("W", (1500, 1550), "north hall 1110")) is False
    assert len(cc.root.sections) == 4
    # removing twice: second time fails
    s = Event("W", (1500, 1550), "north hall 1109")
    assert cc.removeSection("cmpsc", 9, s) is True
    assert cc.removeSection("cmpsc", 9, s) is False


def test_removeSection_course_missing():
    cc = build(KEYS)
    assert cc.removeSection("cmpsc", 8, Event("W", (1500, 1550), "x")) is False
    assert cc.removeSection("bio", 9, Event("W", (1500, 1550), "x")) is False
    assert CourseCatalog().removeSection("cmpsc", 9, Event("W", (1500, 1550), "x")) is False


def test_removeSection_course_with_no_sections():
    cc = build([("art", 10)])
    assert cc.removeSection("art", 10, Event("W", (1500, 1550), "x")) is False


def test_removeSection_non_root():
    cc = build(KEYS)
    s = Event("F", (900, 950), "hall 1")
    cc.addSection("pstat", 10, s)
    assert cc.removeSection("Pstat", 10, s) is True
    assert cc.root.right.right.left.sections == []


# ---------------- removeCourse: missing / empty ----------------
def test_removeCourse_missing():
    cc = build(KEYS)
    assert cc.removeCourse("cmpsc", 8) is False
    assert cc.removeCourse("bio", 24) is False
    assert heads(cc.inOrder()) == SORTED
    assert CourseCatalog().removeCourse("cmpsc", 9) is False


def test_removeCourse_twice():
    cc = build(KEYS)
    assert cc.removeCourse("art", 10) is True
    assert cc.removeCourse("art", 10) is False


# ---------------- Case 1: leaf ----------------
def test_case1_leaf_left_child():
    cc = build(KEYS)
    assert cc.removeCourse("art", 10) is True
    assert cc.root.left.left is None
    assert heads(cc.inOrder()) == [k for k in SORTED if k != "ART 10"]
    assert checkParents(cc.root)


def test_case1_leaf_right_child():
    cc = build(KEYS)
    assert cc.removeCourse("CMPSC", 16) is True
    assert cc.root.left.right is None
    assert checkParents(cc.root)


def test_case1_only_root():
    cc = build([("art", 10)])
    assert cc.removeCourse("ART", 10) is True
    assert cc.root is None
    assert cc.inOrder() == "" and cc.preOrder() == "" and cc.postOrder() == ""
    assert cc.countCoursesByDepartment() == {}


# ---------------- Case 2: one child ----------------
def test_case2_one_left_child_non_root():
    cc = build(KEYS)
    # PSTAT 120 has only a left child (PSTAT 10)
    assert cc.removeCourse("pstat", 120) is True
    assert cc.root.right.right.courseId == 10
    assert cc.root.right.right.department == "PSTAT"
    assert heads(cc.inOrder()) == [k for k in SORTED if k != "PSTAT 120"]
    assert checkParents(cc.root)


def test_case2_one_right_child_non_root():
    cc = build([("math", 4), ("cmpsc", 9), ("cmpsc", 16), ("cmpsc", 24)])
    # CMPSC 9 only has a right child (CMPSC 16)
    assert cc.removeCourse("cmpsc", 9) is True
    assert cc.root.left.courseId == 16
    assert heads(cc.inOrder()) == ["CMPSC 16", "CMPSC 24", "MATH 4"]
    assert checkParents(cc.root)


def test_case2_root_with_left_child():
    # writeup example: CMPSC 9 root, ART 10 left child
    cc = CourseCatalog()
    cc.addCourse("cmpsc", 9, "intermediate python", Event("TR", (1530, 1645), "td-w 1701"), cmpsc9Sections())
    cc.addCourse("art", 10, "introduction to painting", Event("TR", (1300, 1550), "arts 2628"), [])
    assert cc.removeSection("cmpsc", 9, Event("W", (1500, 1550), "north hall 1109"))
    assert cc.removeCourse("cmpsc", 9) is True
    art = "ART 10: INTRODUCTION TO PAINTING\n * Lecture: TR 13:00 - 15:50, ARTS 2628\n"
    assert cc.inOrder() == art
    assert cc.preOrder() == art
    assert cc.root.parent is None


def test_case2_root_with_right_child():
    cc = build([("art", 10), ("cmpsc", 9), ("math", 4)])
    assert cc.removeCourse("art", 10) is True
    assert (cc.root.department, cc.root.courseId) == ("CMPSC", 9)
    assert cc.root.parent is None
    assert heads(cc.inOrder()) == ["CMPSC 9", "MATH 4"]


# ---------------- Case 3: two children ----------------
def test_case3_root_successor_is_leaf():
    cc = build(KEYS)
    # root CMPSC 24: successor = leftmost of right subtree = MATH 3 (a leaf)
    assert cc.removeCourse("cmpsc", 24) is True
    assert (cc.root.department, cc.root.courseId) == ("MATH", 3)
    assert cc.root.right.left is None
    assert heads(cc.inOrder()) == [k for k in SORTED if k != "CMPSC 24"]
    assert checkParents(cc.root)


def test_case3_non_root():
    cc = build(KEYS)
    # CMPSC 9 has two children; successor = CMPSC 16
    assert cc.removeCourse("cmpsc", 9) is True
    assert cc.root.left.courseId == 16
    assert cc.root.left.left.department == "ART"
    assert cc.root.left.right is None
    assert checkParents(cc.root)


def test_case3_successor_has_right_child():
    #        CMPSC 9
    #       /       \
    #    ART 10    PSTAT 120
    #              /
    #          MATH 3
    #               \
    #             MATH 4
    cc = build([("cmpsc", 9), ("art", 10), ("pstat", 120), ("math", 3), ("math", 4)])
    assert cc.removeCourse("cmpsc", 9) is True
    assert (cc.root.department, cc.root.courseId) == ("MATH", 3)
    # MATH 4 moves up into the successor's old spot
    assert cc.root.right.left.courseId == 4
    assert heads(cc.inOrder()) == ["ART 10", "MATH 3", "MATH 4", "PSTAT 120"]
    assert checkParents(cc.root)


def test_case3_successor_is_direct_right_child():
    cc = build([("cmpsc", 9), ("art", 10), ("math", 3), ("math", 4)])
    # successor of CMPSC 9 is MATH 3 (its right child, no left child)
    assert cc.removeCourse("cmpsc", 9) is True
    assert (cc.root.department, cc.root.courseId) == ("MATH", 3)
    assert cc.root.right.courseId == 4
    assert checkParents(cc.root)


def test_case3_keeps_successor_data():
    cc = CourseCatalog()
    cc.addCourse("cmpsc", 9, "intermediate python", lec(), [])
    cc.addCourse("art", 10, "painting", lec(), [])
    s = Event("F", (900, 950), "hall 1")
    cc.addCourse("math", 4, "calculus", Event("TR", (800, 915), "girvetz"), [s])
    assert cc.removeCourse("cmpsc", 9) is True
    assert cc.root.courseName == "CALCULUS"
    assert cc.root.lecture == Event("TR", (800, 915), "girvetz")
    assert cc.root.sections == [s]
    # the moved course still works with the other methods
    assert cc.getAttendableSections("math", 4, "F", (800, 1000)) == "F 09:00 - 09:50, HALL 1\n"
    assert cc.removeSection("math", 4, s) is True


# ---------------- removing everything ----------------
def test_remove_all_courses():
    cc = build(KEYS)
    for dept, cid in KEYS:
        assert cc.removeCourse(dept, cid) is True
        assert checkParents(cc.root)
    assert cc.root is None
    assert cc.countCoursesByDepartment() == {}


def test_remove_then_readd_and_count():
    cc = build(KEYS)
    assert cc.countCoursesByDepartment() == {"ART": 1, "CMPSC": 3, "MATH": 2, "PSTAT": 2}
    cc.removeCourse("cmpsc", 24)
    cc.removeCourse("pstat", 10)
    assert cc.countCoursesByDepartment() == {"ART": 1, "CMPSC": 2, "MATH": 2, "PSTAT": 1}
    assert cc.addCourse("cmpsc", 24, "x", lec(), []) is True
    assert cc.addCourse("cmpsc", 24, "x", lec(), []) is False
    assert heads(cc.inOrder()) == [k for k in SORTED if k != "PSTAT 10"]
    assert checkParents(cc.root)