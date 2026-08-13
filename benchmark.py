import timeit

setup_code = """
voice_names = ["Zephyr", "Puck", "Charon", "Kore", "Fenrir", "Leda", "Orus", "Aoede", "Callirrhoe", "Autonoe", "Enceladus", "Iapetus", "Umbriel", "Algieba", "Despina", "Erinome", "Algenib", "Rasalgethi", "Laomedeia", "Achernar", "Alnilam", "Schedar", "Gacrux", "Pulcherrima", "Achird", "Zubenelgenubi", "Vindemiatrix", "Sadachbia", "Sadaltager", "Sulafar"]
female = ["Zephyr", "Kore", "Leda", "Aoede", "Callirrhoe", "Despina", "Erinome", "Laomedeia", "Achernar", "Gacrux", "Pulcherrima", "Autonoe", "Vindemiatrix"]
"""

baseline_code = """
male = ['Puck', 'Charon', 'Fenrir', 'Orus', 'Enceladus', 'Iapetus', 'Umbriel', 'Algieba', 'Algenib', 'Rasalgethi', 'Alnilam', 'Schedar', 'Achird', 'Zubenelgenubi', 'Sadachbia', 'Sadaltager', 'Sulafar']
for voice_name in voice_names:
    if voice_name not in female:
        male.append(voice_name)
"""

optimized_code = """
female_set = set(female)
male = ['Puck', 'Charon', 'Fenrir', 'Orus', 'Enceladus', 'Iapetus', 'Umbriel', 'Algieba', 'Algenib', 'Rasalgethi', 'Alnilam', 'Schedar', 'Achird', 'Zubenelgenubi', 'Sadachbia', 'Sadaltager', 'Sulafar']
for voice_name in voice_names:
    if voice_name not in female_set:
        male.append(voice_name)
"""

print("Baseline:", timeit.timeit(baseline_code, setup=setup_code, number=100000))
print("Optimized:", timeit.timeit(optimized_code, setup=setup_code, number=100000))
