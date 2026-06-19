from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return emp_code.startswith("RKE") and len(emp_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        self._full_name = " ".join(value.strip().split()).upper()


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.kpi_progress = 0

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.kpi_progress = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name, kpi_target=100000000):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.emp_code}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.emp_code}."
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
        print("Xác thực đối tác bằng Duck Typing thành công!")
    except AttributeError:
        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc "
            "chưa được liên kết liên thông kỹ thuật"
        )


def show_employee_info(emp):
    print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print("Loại nhân sự:", emp.__class__.__name__)
    print("Tổ chức:", emp.company_name)
    print("Mã nhân sự:", emp.emp_code)
    print("Họ và tên:", emp.full_name)
    print("Số giờ làm việc:", emp.working_hours)

    if hasattr(emp, "teaching_slots"):
        print("Số ca đã dạy:", emp.teaching_slots)

    if hasattr(emp, "revenue_generated"):
        print("Doanh số mang về:", f"{emp.revenue_generated:,.0f}")

    print("\nMRO:")
    for cls in emp.__class__.mro():
        print(cls.__name__)


employees = []
current_employee = None

while True:
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới")
    print("2. Xem thông tin & MRO")
    print("3. Ghi nhận công nhật & KPI")
    print("4. Tính lương")
    print("5. Overloading")
    print("6. Giải ngân lương")
    print("7. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        print("\n1. Lecturer")
        print("2. Admission Staff")
        print("3. Hybrid Manager")

        emp_type = input("Chọn loại: ")
        code = input("Nhập mã nhân sự: ")

        if not BaseEmployee.validate_employee_code(code):
            print("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
            continue

        name = input("Nhập họ tên: ")

        if emp_type == "1":
            current_employee = Lecturer(code, name)
        elif emp_type == "2":
            current_employee = AdmissionStaff(code, name)
        elif emp_type == "3":
            current_employee = HybridManager(code, name)
        else:
            print("Loại không hợp lệ")
            continue

        employees.append(current_employee)

        print("Tuyển dụng thành công!")
        print("Tên nhân sự:", current_employee.full_name)

    elif choice == "2":
        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        show_employee_info(current_employee)

    elif choice == "3":
        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        print("1. Ghi nhận đứng lớp")
        print("2. Cập nhật KPI")

        action = input("Chọn: ")

        try:
            if action == "1":
                if isinstance(current_employee, (Lecturer, HybridManager)):
                    current_employee.conduct_class()
                    print("Ghi nhận thành công!")
                else:
                    print("Chức năng chỉ dành cho Lecturer hoặc Hybrid.")

            elif action == "2":
                value = float(input("Nhập giá trị KPI: "))
                current_employee.update_kpi(value)
                print("Cập nhật thành công!")

        except ValueError as e:
            print(e)

    elif choice == "4":
        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        salary = current_employee.calculate_salary()
        print(f"Tổng lương: {salary:,.0f} VND")

    elif choice == "5":
        if len(employees) < 2:
            print("Cần tối thiểu 2 nhân sự.")
            continue

        for i, emp in enumerate(employees):
            print(f"{i + 1}. {emp.emp_code} - {emp.full_name}")

        idx = int(input("Chọn nhân sự đối ứng: ")) - 1
        other = employees[idx]

        print("Kết quả so sánh (__lt__):", current_employee < other)
        print("Kết quả cộng (__add__):", current_employee + other)

    elif choice == "6":
        if current_employee is None:
            print("Chưa có nhân sự.")
            continue

        amount = float(input("Nhập số tiền giải ngân: "))

        print("1. Vietcombank")
        print("2. Techcombank")

        bank = input("Chọn: ")

        if bank == "1":
            service = VietcombankCorporateService()
        elif bank == "2":
            service = TechcombankCorporateService()
        else:
            service = object()

        execute_payroll(service, current_employee, amount)

    elif choice == "7":
        print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
        break

    else:
        print("Lựa chọn không hợp lệ.")