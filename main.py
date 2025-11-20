import numpy as np  # for numerical operations
import skfuzzy as fuzz  # for fuzzy logic operations
from skfuzzy import control as ctrl  # for fuzzy control system

# Inputs
taste = ctrl.Antecedent(np.arange(0, 11, 1), 'taste')
spiciness = ctrl.Antecedent(np.arange(0, 11, 1), 'spiciness')
texture = ctrl.Antecedent(np.arange(0, 11, 1), 'texture')
sweetness = ctrl.Antecedent(np.arange(0, 11, 1), 'sweetness')

# Output
suitability = ctrl.Consequent(np.arange(0, 11, 1), 'suitability')

# 3 membership levels for each input: Poor, Average, Good
taste.automf(3)
spiciness.automf(3)
texture.automf(3)
sweetness.automf(3)

# Membership functions for output
suitability['bad'] = fuzz.trimf(suitability.universe, [0, 0, 5])
suitability['medium'] = fuzz.trimf(suitability.universe, [2, 5, 8])
suitability['good'] = fuzz.trimf(suitability.universe, [5, 10, 10])

# Rules
rule1 = ctrl.Rule(taste['good'] & spiciness['average'], suitability['good'])
rule2 = ctrl.Rule(taste['poor'] & texture['poor'], suitability['bad'])
rule3 = ctrl.Rule(taste['average'] & sweetness['good'], suitability['medium'])
rule4 = ctrl.Rule(taste['good'] & texture['good'], suitability['good'])
rule5 = ctrl.Rule(spiciness['good'] & sweetness['poor'], suitability['bad'])
rule6 = ctrl.Rule(spiciness['average'] & texture['average'], suitability['medium'])
rule7 = ctrl.Rule(taste['average'] & spiciness['poor'], suitability['medium'])
rule8 = ctrl.Rule(taste['poor'] & sweetness['poor'], suitability['bad'])
rule9 = ctrl.Rule(texture['good'] & sweetness['good'], suitability['good'])
rule10 = ctrl.Rule(sweetness['average'] & texture['average'], suitability['medium'])

# Control system and simulation engine
suitability_ctrl = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4, rule5,
    rule6, rule7, rule8, rule9, rule10
])
suitability_simulation = ctrl.ControlSystemSimulation(suitability_ctrl)

# Main loop: user interaction
while True:
    dish_name = input("\n Which dish would you like to rate? ")

    print("\nPlease rate each feature from 0 to 10:")
    try:
        taste_input = float(input("Taste (0–10): "))
        spiciness_input = float(input("Spiciness (0–10): "))
        texture_input = float(input("Texture (0–10): "))
        sweetness_input = float(input("Sweetness (0–10): "))

        # Check if inputs are within valid range
        if not all(0 <= x <= 10 for x in [taste_input, spiciness_input, texture_input, sweetness_input]):
            print("Please enter values between 0 and 10 for all features.")
            continue

        # Feed inputs into the system
        suitability_simulation.input['taste'] = taste_input
        suitability_simulation.input['spiciness'] = spiciness_input
        suitability_simulation.input['texture'] = texture_input
        suitability_simulation.input['sweetness'] = sweetness_input

        # Run the system
        suitability_simulation.compute()

        # Print the result
        if 'suitability' in suitability_simulation.output:
            score = suitability_simulation.output['suitability']
            print(f"\nSuitability Score for '{dish_name}': {score:.2f}/10")

            # Show result graph
            suitability.view(sim=suitability_simulation)

        else:
            print("System could not compute a result with current inputs.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")

    # Ask user if they want to continue
    again = input("\nWould you like to rate another dish? (y/n): ")
    if again.lower() != 'y':
        print("Exiting the expert system. Thank you!")
        break
