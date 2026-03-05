import py_serializable

@py_serializable.serializable_class
class Banking:
  def __init__(self, *, Bid: str, date: str, number: str, name: str, type: str, transacType: str, amount: str, method: str, previous: str, current: str) -> None:
    self._Bid = Bid
    self._date = date
    self._number = number
    self._name = name
    self._type = type
    self._transacType = transacType
    self._amount = amount
    self._method = method
    self._previous = previous
    self._current = current

  @property
  def Bid(self) -> str:
    return self._Bid
  
  @property
  def date(self) -> str:
    return self._date
  
  @property
  def number(self) -> str:
    return self._number
  
  @property
  def name(self) -> str:
    return self._name
  
  @property
  def type(self) -> str:
    return self._type
  
  @property
  def transacType(self) -> str:
    return self._transacType
  
  @property
  def amount(self) -> str:
    return self._amount
  
  @property
  def method(self) -> str:
    return self._method
  
  @property
  def previous(self) -> str:
    return self._previous
  
  @property
  def current(self) -> str:
    return self._current