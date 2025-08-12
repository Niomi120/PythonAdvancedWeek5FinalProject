import csv
import matplotlib.pyplot as plt

filename = 'data.csv'

def generatepopulation_per_continent(filename):
  '''Generate a dictionary of population per continent over time. With the format {''''Africa'':''''{year}''{population}'}'''
  
  output= {}
  with open(filename, 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for line in reader:
      continent = line['continent']
      year = int(line['year'])
      population = int(line['population'])
      
      if continent not in output:
        output[continent] = {'Year': [], 'Population': []}
      output[continent]['Year'].append(year)
      output[continent]['Population'].append(population)
      
    return output

def populationplotter(population_dictionary):
  '''Plot the population per continent over time.'''
  for continent in population_dictionary:
    year= population_dictionary[continent]['Year']
    population= population_dictionary[continent]['Population']
    plt.plot(year, population, label=continent, marker='o', linestyle='dashed', alpha=0.5)
  plt.xlabel('Year.')
  plt.ylabel('Internet Users (In Billions).')
  plt.title('Internet Using Population Per Continent Over Time.')
  plt.legend()
  plt.grid(True)
  plt.tight_layout()
  plt.show()

population_per_continent= generatepopulation_per_continent(filename)
populationplotter(population_per_continent)