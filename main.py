line = "Brown-butter donut: whisk 250g flour, 50g sugar, 7g yeast, 120ml warm milk, 1 egg, 40g brown butter; proof 1h, roll 1cm, cut rings, proof 30m, fry 170C 1m/side, glaze with 100g icing sugar + 2 tbsp milk + pinch salt."
print(line, end="")
import os; os.makedirs('/output', exist_ok=True); open('/output/entry.txt','w').write(line)
