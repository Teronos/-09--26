from __future__ import annotations


def problem1() -> int:
    n = input().strip()
    result = 1
    for digit in n:
        result *= int(digit)
    return result


def problem2() -> str:
    n = input().strip()
    # нечетные позиции (1, 3, 5) и четные (2, 4, 6), без проверки внутри цикла
    odd_sum = sum(int(d) for d in n[::2])
    even_sum = sum(int(d) for d in n[1::2])
    return str(odd_sum) + str(even_sum)


def problem3() -> float:
    n = int(input())
    total = 0
    count = 0
    for _ in range(n):
        x = int(input())
        if x % 3 == 0:
            total += x
            count += 1
    if count == 0:
        return -1
    return total / count


def problem4() -> int:
    a = int(input())
    prev, cur = 1, 1
    index = 2
    while cur < a:
        prev, cur = cur, prev + cur
        index += 1
    if cur == a:
        return index
    return -1


def problem5() -> str:
    n = int(input())
    powers = []
    power = 1
    while power <= n:
        powers.append(str(power))
        power *= 2
    return " ".join(powers)


def problem6() -> int:
    n = int(input())
    count = 0
    for _ in range(n):
        if int(input()) > 0:
            count += 1
    return count


def problem7() -> int:
    max_value = 0
    count = 0
    x = int(input())
    while x != 0:
        if x > max_value:
            max_value = x
            count = 1
        elif x == max_value:
            count += 1
        x = int(input())
    return count


class Laptop:
    brand: str
    model: str
    price: float
    _laptop_name: str

    def __init__(self, brand: str, model: str, price: float) -> None:
        self.brand = brand
        self.model = model
        self.price = price
        self._laptop_name = f"{brand} {model}"

    def laptop_name(self) -> str:
        return self._laptop_name


def problem8() -> str:
    brand = input()
    model = input()
    price = float(input())
    laptop = Laptop(brand, model, price)
    return laptop.laptop_name()


class Promise:
    id: int
    salary: float
    paid: bool

    def __init__(self, id: int, salary: float) -> None:
        self.id = id
        self.salary = salary
        self.paid = False


class Employee:
    first_name: str
    second_name: str
    id: int
    promise: Promise

    def __init__(self, first_name: str, second_name: str, id: int, salary: float) -> None:
        self.first_name = first_name
        self.second_name = second_name
        self.id = id
        self.promise = Promise(id, salary)


class Director(Employee):
    company: Company

    def __init__(self, company: Company, first_name: str, second_name: str, id: int, salary: float) -> None:
        super().__init__(first_name, second_name, id, salary)
        self.company = company

    def check_promises(self) -> bool:
        # директор проверяет, всем ли в компании выплатили зарплату
        return all(worker.promise.paid for worker in self.company.workers())


class Company:
    balance: float
    _director: Director | None
    employees: list[Employee]

    def __init__(self, balance: float = 0.0) -> None:
        self.balance = balance
        self._director = None
        self.employees = []

    def create_director(self, first_name: str, second_name: str, Id: int, salary: float) -> None:
        self._director = Director(self, first_name, second_name, Id, salary)

    def create_employee(self, first_name: str, second_name: str, Id: int, salary: float) -> None:
        self.employees.append(Employee(first_name, second_name, Id, salary))

    def director(self) -> Director:
        if self._director is None:
            raise ValueError("у компании нет директора")
        return self._director

    def workers(self) -> list[Employee]:
        result: list[Employee] = []
        if self._director is not None:
            result.append(self._director)
        result.extend(self.employees)
        return result

    def set_profit(self, profit: float) -> None:
        self.balance += profit

    def fulfill_promise(self) -> bool:
        workers = self.workers()
        total = sum(worker.promise.salary for worker in workers)

        if self.balance < total:
            for worker in workers:
                worker.promise.paid = False
            return False

        self.balance -= total
        for worker in workers:
            worker.promise.paid = True
        return True


def problem9() -> str:
    vk = Company(balance=50)
    vk.create_director(first_name="Владимир", second_name="Кириенко", Id=1, salary=15)
    vk.create_employee(first_name="Елена", second_name="Иванова", Id=2, salary=8)
    vk.create_employee(first_name="Виктор", second_name="Кузнецов", Id=3, salary=6)

    vk.set_profit(145.12)
    vk.fulfill_promise()
    director = vk.director()
    first = director.check_promises()

    vk.set_profit(-200)
    vk.fulfill_promise()
    second = director.check_promises()

    return f"{first} {second}"


if __name__ == "__main__":
    match int(input()):
        case 1:
            print(problem1())
        case 2:
            print(problem2())
        case 3:
            print(problem3())
        case 4:
            print(problem4())
        case 5:
            print(problem5())
        case 6:
            print(problem6())
        case 7:
            print(problem7())
        case 8:
            print(problem8())
        case 9:
            print(problem9())
        case _:
            print("нет такой задачи")
