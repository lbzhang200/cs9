import pytest
from Event import Event
from CourseCatalogNode import CourseCatalogNode
from CourseCatalog import CourseCatalog


def cmpsc9Sections():
    return [
        Event("W", (1400, 1450), "north hall 1109"),
        Event("W", (1500, 1550), "north hall 1109"),
        Event("W", (1600, 1650), "north hall 1109"),
        Event("W", (1700, 1750), "girvetz hall 1112"),
    ]


def cmpsc9Lecture():
    return Event("TR", (1530, 1645), "td-w 1701")


CMPSC9_STR = (
    "CMPSC 9: INTERMEDIATE PYTHON\n"
    " * Lecture: TR 15:30 - 16:45, TD-W 1701\n"
    " + Section: W 14:00 - 14:50, NORTH HALL 1109\n"
    " + Section: W 15:00 - 15:50, NORTH HALL 1109\n"
    " + Section: W 16:00 - 16:50, NORTH HALL 1109\n"
    " + Section: W 17:00 - 17:50, GIRVETZ HALL 1112\n"
)


def buildExampleTree():
    cc = CourseCatalog()
    lec = Event("MW", (1000, 1050), "phelps 1160")
    assert cc.addCourse("cmpsc", 9, "intermediate python", cmpsc9Lecture(), cmpsc9Sections())
    assert cc.addCourse("CMPSC", 270, "advanced topics", lec, [])
    assert cc.addCourse("Cmpsc", 8, "intro to cs", lec, [])
    assert cc.addCourse("pstat", 131, "machine learning", lec, [])
    return cc


def test_event_init_uppercase_location():
    e = Event("TR", (1530, 1645), "td-w 1701")
    assert e.day == "TR"
    assert e.time == (1530, 1645)
    assert e.location == "TD-W 1701"


def test_event_eq():
    e1 = Event("TR", (1530, 1645), "td-w 1701")
    e2 = Event("TR", (1530, 1645), "TD-W 1701")
    e3 = Event("TR", (1530, 1645), "td-w 1702")
    e4 = Event("MW", (1530, 1645), "td-w 1701")
    e5 = Event("TR", (1530, 1700), "td-w 1701")
    assert e1 == e2
    assert not (e1 == e3)
    assert not (e1 == e4)
    assert not (e1 == e5)


def test_event_str():
    assert str(Event("TR", (1530, 1645), "td-w 1701")) == "TR 15:30 - 16:45, TD-W 1701"
    assert str(Event("F", (0, 2359), "hall 101")) == "F 00:00 - 23:59, HALL 101"
    assert str(Event("M", (800, 905), "a")) == "M 08:00 - 09:05, A"


def test_node_init():
    lec = cmpsc9Lecture()
    secs = cmpsc9Sections()
    n = CourseCatalogNode("cmpsc", 9, "intermediate python", lec, secs)
    assert n.department == "CMPSC"
    assert n.courseId == 9
    assert n.courseName == "INTERMEDIATE PYTHON"
    assert n.lecture == lec
    assert n.sections == secs
    assert n.parent is None and n.left is None and n.right is None


def test_node_str_with_sections():
    n = CourseCatalogNode("cmpsc", 9, "intermediate python", cmpsc9Lecture(), cmpsc9Sections())
    assert str(n) == CMPSC9_STR


def test_node_str_no_sections():
    n = CourseCatalogNode("art", 10, "introduction to painting",
                          Event("TR", (1300, 1550), "arts 2628"), [])
    assert str(n) == "ART 10: INTRODUCTION TO PAINTING\n * Lecture: TR 13:00 - 15:50, ARTS 2628\n"


def test_catalog_init():
    cc = CourseCatalog()
    assert cc.root is None
    assert cc.inOrder() == ""
    assert cc.preOrder() == ""
    assert cc.postOrder() == ""
    assert cc.countCoursesByDepartment() == {}


def test_addCourse_structure():
    cc = buildExampleTree()
    r = cc.root
    assert (r.department, r.courseId) == ("CMPSC", 9)
    assert (r.left.department, r.left.courseId) == ("CMPSC", 8)
    assert (r.right.department, r.right.courseId) == ("CMPSC", 270)
    assert (r.right.right.department, r.right.right.courseId) == ("PSTAT", 131)
    assert r.parent is None
    assert r.left.parent is r
    assert r.right.parent is r
    assert r.right.right.parent is r.right


def test_addCourse_duplicate():
    cc = buildExampleTree()
    lec = Event("M", (900, 950), "x")
    assert cc.addCourse("cmpsc", 9, "something else", lec, []) is False
    assert cc.addCourse("PSTAT", 131, "dup", lec, []) is False
    # unchanged
    assert cc.root.courseName == "INTERMEDIATE PYTHON"


def test_addCourse_numeric_not_string_order():
    cc = CourseCatalog()
    lec = Event("M", (900, 950), "x")
    cc.addCourse("cmpsc", 100, "a", lec, [])
    cc.addCourse("cmpsc", 9, "b", lec, [])
    cc.addCourse("cmpsc", 24, "c", lec, [])
    assert cc.root.left.courseId == 9
    assert cc.root.left.right.courseId == 24


def test_addSection():
    cc = buildExampleTree()
    s5 = Event("F", (0, 2359), "fluent-python-in-one-day hall 101")
    assert cc.addSection("cmpsc", 9, s5) is True
    assert cc.root.sections[-1] == s5
    assert len(cc.root.sections) == 5
    s = Event("M", (800, 850), "z")
    assert cc.addSection("Pstat", 131, s) is True
    assert cc.root.right.right.sections == [s]


def test_addSection_missing():
    cc = buildExampleTree()
    assert cc.addSection("math", 8, Event("M", (800, 850), "z")) is False
    assert CourseCatalog().addSection("cmpsc", 9, Event("M", (800, 850), "z")) is False


def test_traversals_example():
    cc = CourseCatalog()
    cc.addCourse("cmpsc", 9, "intermediate python", cmpsc9Lecture(), cmpsc9Sections())
    cc.addSection("cmpsc", 9, Event("F", (0, 2359), "fluent-python-in-one-day hall 101"))
    cc.addCourse("art", 10, "introduction to painting", Event("TR", (1300, 1550), "arts 2628"), [])
    art = "ART 10: INTRODUCTION TO PAINTING\n * Lecture: TR 13:00 - 15:50, ARTS 2628\n"
    cmp = CMPSC9_STR + " + Section: F 00:00 - 23:59, FLUENT-PYTHON-IN-ONE-DAY HALL 101\n"
    assert cc.inOrder() == art + cmp
    assert cc.preOrder() == cmp + art
    assert cc.postOrder() == art + cmp


def test_traversals_order():
    cc = buildExampleTree()
    def heads(s):
        return [line for line in s.split("\n") if line and not line.startswith(" ")]
    assert heads(cc.inOrder()) == ["CMPSC 8: INTRO TO CS", "CMPSC 9: INTERMEDIATE PYTHON",
                                   "CMPSC 270: ADVANCED TOPICS", "PSTAT 131: MACHINE LEARNING"]
    assert heads(cc.preOrder()) == ["CMPSC 9: INTERMEDIATE PYTHON", "CMPSC 8: INTRO TO CS",
                                    "CMPSC 270: ADVANCED TOPICS", "PSTAT 131: MACHINE LEARNING"]
    assert heads(cc.postOrder()) == ["CMPSC 8: INTRO TO CS", "PSTAT 131: MACHINE LEARNING",
                                     "CMPSC 270: ADVANCED TOPICS", "CMPSC 9: INTERMEDIATE PYTHON"]


def test_getAttendableSections():
    cc = buildExampleTree()
    assert cc.getAttendableSections("cmpsc", 9, "W", (1500, 1700)) == (
        "W 15:00 - 15:50, NORTH HALL 1109\nW 16:00 - 16:50, NORTH HALL 1109\n")
    # exact boundaries inclusive
    assert cc.getAttendableSections("CMPSC", 9, "W", (1400, 1450)) == "W 14:00 - 14:50, NORTH HALL 1109\n"
    # wrong day
    assert cc.getAttendableSections("cmpsc", 9, "M", (0, 2359)) == ""
    # too narrow window
    assert cc.getAttendableSections("cmpsc", 9, "W", (1410, 1500)) == ""


def test_getAttendableSections_edge():
    cc = buildExampleTree()
    assert cc.getAttendableSections("cmpsc", 8, "W", (0, 2359)) == ""      # no sections
    assert cc.getAttendableSections("math", 8, "W", (0, 2359)) == ""       # no course
    assert CourseCatalog().getAttendableSections("cmpsc", 9, "W", (0, 2359)) == ""


def test_countCoursesByDepartment():
    cc = buildExampleTree()
    assert cc.countCoursesByDepartment() == {"CMPSC": 3, "PSTAT": 1}
    cc.addCourse("art", 10, "painting", Event("TR", (1300, 1550), "arts"), [])
    cc.addCourse("cmpsc", 9, "dup", Event("TR", (1300, 1550), "arts"), [])  # duplicate ignored
    assert cc.countCoursesByDepartment() == {"ART": 1, "CMPSC": 3, "PSTAT": 1}
