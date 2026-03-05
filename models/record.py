import py_serializable

@py_serializable.serializable_class
class Record:
  def __init__(self, *, name: str, studentno: str, section: str, department: str, age: str, address: str, birthday: str) -> None:
    self._name = name
    self._studentno = studentno
    self._section = section
    self._department = department
    self._age = age
    self._address = address
    self._birthday = birthday

  @property
  def name(self) -> str:
    return self._name
  
  @property
  def studentno(self) -> str:
    return self._studentno
  
  @property
  def section(self) -> str:
    return self._section
  
  @property
  def department(self) -> str:
    return self._department
  
  @property
  def age(self) -> str:
    return self._age
  
  @property
  def address(self) -> str:
    return self._address
  
  @property
  def birthday(self) -> str:
    return self._birthday
