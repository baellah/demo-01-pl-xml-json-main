import py_serializable

@py_serializable.serializable_class
class Entertainment:
  def __init__(self, *, title: str, year: str, rating: str, director: str, producer: str, music: str) -> None:
    self._title = title
    self._year = year
    self._rating = rating
    self._director = director
    self._producer = producer
    self._music = music

  @property
  def title(self) -> str:
    return self._title
  
  @property
  def year(self) -> str:
    return self._year
  
  @property
  def rating(self) -> str:
    return self._rating
  
  @property
  def director(self) -> str:
    return self._director
  
  @property
  def producer(self) -> str:
    return self._producer
  
  @property
  def music(self) -> str:
    return self._music