import py_serializable

@py_serializable.serializable_class
class Retail:
  def __init__(self, *, name: str, brand: str, price: str, color: str, chip: str, connectivity: str, stock: str, location: str) -> None:
    self._name = name
    self._brand = brand
    self._price = price
    self._color = color
    self._chip = chip
    self._connectivity = connectivity
    self._stock = stock
    self._location = location

  @property
  def name(self) -> str:
    return self._name
  
  @property
  def brand(self) -> str:
    return self._brand
  
  @property
  def price(self) -> str:
    return self._price
  
  @property
  def color(self) -> str:
    return self._color
  
  @property
  def chip(self) -> str:
    return self._chip
  
  @property
  def connectivity(self) -> str:
    return self._connectivity
  
  @property
  def stock(self) -> str:
    return self._stock
  
  @property
  def location(self) -> str:
    return self._location