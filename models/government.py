import py_serializable

@py_serializable.serializable_class
class Government:
  def __init__(self, *, name: str, position: str, party: str, age: str, hometown: str, education: str, advocacy: str, priority1: str, priority2: str, priority3: str, priority4: str, slogan: str, serviceyears: str, prevRole: str, color: str) -> None:
    self._name = name
    self._position = position
    self._party = party
    self._age = age
    self._hometown = hometown
    self._education = education
    self._advocacy = advocacy
    self._priority1 = priority1
    self._priority2 = priority2
    self._priority3 = priority3
    self._priority4 = priority4
    self._slogan = slogan
    self._serviceyears = serviceyears
    self._prevRole = prevRole
    self._color = color

  @property
  def name(self) -> str:
    return self._name
  
  @property
  def position(self) -> str:
    return self._position
  
  @property
  def party(self) -> str:
    return self._party
  
  @property
  def age(self) -> str:
    return self._age
  
  @property
  def hometown(self) -> str:
    return self._hometown
  
  @property
  def education(self) -> str:
    return self._education
  
  @property
  def advocacy(self) -> str:
    return self._advocacy
  
  @property
  def priority1(self) -> str:
    return self._priority1
  
  @property
  def priority2(self) -> str:
    return self._priority2
  
  @property
  def priority3(self) -> str:
    return self._priority3
  
  @property
  def priority4(self) -> str:
    return self._priority4
  
  @property
  def slogan(self) -> str:
    return self._slogan
  
  @property
  def serviceyears(self) -> str:
    return self._serviceyears
  
  @property
  def prevRole(self) -> str:
    return self._prevRole
  
  @property
  def color(self) -> str:
    return self._color