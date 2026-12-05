"""
أداة هندسية لحساب التدرج الهيدروستاتيكي وضغط قاع البئر الساكن (Static BHP).
التخصص: هندسة البترول (Petroleum Engineering)
"""

# ثابت التحويل في الوحدات الحقلية الأمريكية (Field Units)
HYDROSTATIC_CONSTANT = 0.052


def validate_inputs(mud_weight: float, tvd: float, surface_pressure: float) -> None:
    """التحقق من صحة المدخلات الهندسية ومنع القيم غير المنطقية."""
    if mud_weight <= 0:
        raise ValueError("خطأ: كثافة سائل الحفر (Mud Weight) يجب أن تكون أكبر من الصفر.")
    if tvd <= 0:
        raise ValueError("خطأ: العمق الرأسي الحقيقي (TVD) يجب أن يكون أكبر من الصفر.")
    if surface_pressure < 0:
        raise ValueError("خطأ: الضغط السطحي لا يمكن أن يكون قيمة سالبة.")
    if mud_weight > 25.0:
        raise ValueError("خطأ: كثافة سائل الحفر تتجاوز الحد الفيزيائي الواقعي (25 ppg).")


def calculate_pressure_gradient(mud_weight: float) -> float:
    """حساب تدرج الضغط (Pressure Gradient) بوحدة psi/ft."""
    return HYDROSTATIC_CONSTANT * mud_weight


def calculate_hydrostatic_pressure(gradient: float, tvd: float) -> float:
    """حساب الضغط الهيدروستاتيكي (Hydrostatic Pressure) بوحدة psi."""
    return gradient * tvd


def calculate_bottomhole_pressure(hydrostatic_pressure: float, surface_pressure: float) -> float:
    """حساب ضغط قاع البئر الكلي (Bottomhole Pressure) بوحدة psi."""
    return hydrostatic_pressure + surface_pressure


def run_analysis(mud_weight: float, tvd: float, surface_pressure: float = 0.0) -> None:
    """دالة رئيسية لتشغيل الحسابات وعرض النتائج بشكل منسق مع الوحدات."""
    print("=" * 50)
    print(f"المدخلات: الكثافة = {mud_weight} ppg | العمق = {tvd} ft | الضغط السطحي = {surface_pressure} psi")
    try:
        validate_inputs(mud_weight, tvd, surface_pressure)
        gradient = calculate_pressure_gradient(mud_weight)
        p_hyd = calculate_hydrostatic_pressure(gradient, tvd)
        bhp = calculate_bottomhole_pressure(p_hyd, surface_pressure)

        print(f"-> تدرج الضغط (Pressure Gradient): {gradient:.4f} psi/ft")
        print(f"-> الضغط الهيدروستاتيكي (Hydrostatic Pressure): {p_hyd:.2f} psi")
        print(f"-> ضغط قاع البئر الكلي (Total BHP): {bhp:.2f} psi")
    except ValueError as error:
        print(f"[تنبيه مدخلات]: {error}")
    print("=" * 50)


if __name__ == "__main__":
    print("--- تشغيل أمثلة التحقق القياسية ---")
    run_analysis(mud_weight=10.0, tvd=10000.0, surface_pressure=0.0)
    run_analysis(mud_weight=12.5, tvd=8500.0, surface_pressure=250.0)

    print("\n--- اختبار التعامل مع المدخلات الخاطئة ---")
    run_analysis(mud_weight=-5.0, tvd=10000.0, surface_pressure=0.0)
    run_analysis(mud_weight=10.0, tvd=0.0, surface_pressure=100.0)
