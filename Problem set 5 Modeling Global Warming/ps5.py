# -*- coding: utf-8 -*-
# Problem Set 5: Experimental Analysis
# Name:
# Collaborators (discussion):
# Time:

import pylab
import re
import random

# cities in our weather data
CITIES = [
    'BOSTON',
    'SEATTLE',
    'SAN DIEGO',
    'PHILADELPHIA',
    'PHOENIX',
    'LAS VEGAS',
    'CHARLOTTE',
    'DALLAS',
    'BALTIMORE',
    'SAN JUAN',
    'LOS ANGELES',
    'MIAMI',
    'NEW ORLEANS',
    'ALBUQUERQUE',
    'PORTLAND',
    'SAN FRANCISCO',
    'TAMPA',
    'NEW YORK',
    'DETROIT',
    'ST LOUIS',
    'CHICAGO'
]

TRAINING_INTERVAL = range(1961, 2010)
TESTING_INTERVAL = range(2010, 2016)

"""
Begin helper code
"""


class Climate(object):
    """
    The collection of temperature records loaded from given csv file
    """

    def __init__(self, filename):
        """
        Initialize a Climate instance, which stores the temperature records
        loaded from a given csv file specified by filename.

        Args:
            filename: name of the csv file (str)
        """
        self.rawdata = {}

        f = open(filename, 'r')
        header = f.readline().strip().split(',')
        for line in f:
            items = line.strip().split(',')

            date = re.match('(\d\d\d\d)(\d\d)(\d\d)',
                            items[header.index('DATE')])
            year = int(date.group(1))
            month = int(date.group(2))
            day = int(date.group(3))

            city = items[header.index('CITY')]
            temperature = float(items[header.index('TEMP')])
            if city not in self.rawdata:
                self.rawdata[city] = {}
            if year not in self.rawdata[city]:
                self.rawdata[city][year] = {}
            if month not in self.rawdata[city][year]:
                self.rawdata[city][year][month] = {}
            self.rawdata[city][year][month][day] = temperature

        f.close()

    def get_yearly_temp(self, city, year):
        """
        Get the daily temperatures for the given year and city.

        Args:
            city: city name (str)
            year: the year to get the data for (int)

        Returns:
            a 1-d pylab array of daily temperatures for the specified year and
            city
        """
        temperatures = []
        assert city in self.rawdata, "provided city is not available"
        assert year in self.rawdata[city], "provided year is not available"
        for month in range(1, 13):
            for day in range(1, 32):
                if day in self.rawdata[city][year][month]:
                    temperatures.append(self.rawdata[city][year][month][day])
        return pylab.array(temperatures)

    def get_daily_temp(self, city, month, day, year):
        """
        Get the daily temperature for the given city and time (year + date).

        Args:
            city: city name (str)
            month: the month to get the data for (int, where January = 1,
                December = 12)
            day: the day to get the data for (int, where 1st day of month = 1)
            year: the year to get the data for (int)

        Returns:
            a float of the daily temperature for the specified time (year +
            date) and city
        """
        assert city in self.rawdata, "provided city is not available"
        assert year in self.rawdata[city], "provided year is not available"
        assert month in self.rawdata[city][year], "provided month is not available"
        assert day in self.rawdata[city][year][month], "provided day is not available"
        return self.rawdata[city][year][month][day]


def se_over_slope(x, y, estimated, model):
    """
    For a linear regression model, calculate the ratio of the standard error of
    this fitted curve's slope to the slope. The larger the absolute value of
    this ratio is, the more likely we have the upward/downward trend in this
    fitted curve by chance.

    Args:
        x: an 1-d pylab array with length N, representing the x-coordinates of
            the N sample points
        y: an 1-d pylab array with length N, representing the y-coordinates of
            the N sample points
        estimated: an 1-d pylab array of values estimated by a linear
            regression model
        model: a pylab array storing the coefficients of a linear regression
            model

    Returns:
        a float for the ratio of standard error of slope to slope
    """
    assert len(y) == len(estimated)
    assert len(x) == len(estimated)
    EE = ((estimated - y)**2).sum()
    var_x = ((x - x.mean())**2).sum()
    SE = pylab.sqrt(EE/(len(x)-2)/var_x)
    return SE/model[0]


"""
End helper code
"""
climate = Climate("data.csv")


def generate_models(x, y, degs):
    """
    Generate regression models by fitting a polynomial for each degree in degs
    to points (x, y).

    Args:
        x: an 1-d pylab array with length N, representing the x-coordinates of
            the N sample points
        y: an 1-d pylab array with length N, representing the y-coordinates of
            the N sample points
        degs: a list of degrees of the fitting polynomial

    Returns:
        a list of pylab arrays, where each array is a 1-d array of coefficients
        that minimizes the squared error of the fitting polynomial
    """
    # TODO
    return [pylab.polyfit(x, y, deg) for deg in degs]


def r_squared(y, estimated):
    """
    Calculate the R-squared error term.

    Args:
        y: 1-d pylab array with length N, representing the y-coordinates of the
            N sample points
        estimated: an 1-d pylab array of values estimated by the regression
            model

    Returns:
        a float for the R-squared error term
    """
    # TODO
    return 1 - (((y - estimated)**2).sum() / ((y - y.mean())**2).sum())


def evaluate_models_on_training(x, y, models):
    """
    For each regression model, compute the R-squared value for this model with the
    standard error over slope of a linear regression line (only if the model is
    linear), and plot the data along with the best fit curve.

    For the plots, you should plot data points (x,y) as blue dots and your best
    fit curve (aka model) as a red solid line. You should also label the axes
    of this figure appropriately and have a title reporting the following
    information:
        degree of your regression model,
        R-square of your model evaluated on the given data points,
        and SE/slope (if degree of this model is 1 -- see se_over_slope).

    Args:
        x: an 1-d pylab array with length N, representing the x-coordinates of
            the N sample points
        y: an 1-d pylab array with length N, representing the y-coordinates of
            the N sample points
        models: a list containing the regression models you want to apply to
            your data. Each model is a pylab array storing the coefficients of
            a polynomial.

    Returns:
        None
    """
    # TODO

    for model in models:
        pylab.figure()
        pylab.plot(x, y, "bo", label="Actual values")

        estimated = pylab.polyval(model, x)
        deg = len(model) - 1
        r2 = r_squared(y, estimated)

        if deg == 1:
            ratio = se_over_slope(x, y, estimated, model)
            pylab.plot(x, estimated, "r-", label="Linear fit")
            pylab.title(f"1st degree fit, SE/slope: {ratio:.4f}, r2: {r2:.4f}")
        else:
            pylab.plot(x, estimated, "r-", label=f"{deg} degree fit")
            pylab.title(f"Fit of degree {deg}, r2: {r2:.4f}")

        pylab.xlabel("Year")
        pylab.ylabel("Temperature")
        pylab.legend(loc="best")
        pylab.show()


def gen_cities_avg(climate, multi_cities, years):
    """
    Compute the average annual temperature over multiple cities.

    Args:
        climate: instance of Climate
        multi_cities: the names of cities we want to average over (list of str)
        years: the range of years of the yearly averaged temperature (list of
            int)

    Returns:
        a pylab 1-d array of floats with length = len(years). Each element in
        this array corresponds to the average annual temperature over the given
        cities for a given year.
    """
    # TODO

    yearly_temps = []

    for year in years:
        city_temps = []
        for city in multi_cities:
            # mean temperature for this city in this year
            city_temps.append(climate.get_yearly_temp(city, year).mean())
        # average across cities
        yearly_temps.append(pylab.array(city_temps).mean())

    return pylab.array(yearly_temps)


def moving_average(y, window_length):
    """
    Compute the moving average of y with specified window length.

    Args:
        y: an 1-d pylab array with length N, representing the y-coordinates of
            the N sample points
        window_length: an integer indicating the window length for computing
            moving average

    Returns:
        an 1-d pylab array with the same length as y storing moving average of
        y-coordinates of the N sample points
    """
    # TODO
    mov_avr_y = []
    N = len(y)

    for i in range(N):
        # Define the start of the window: either 0 or (i - window_length + 1)
        start = max(0, i - window_length + 1)
        # Slice the array for the current window
        window = pylab.array(y[start:i+1])
        # Compute the mean of this window
        mov_avr_y.append(window.mean())

    return pylab.array(mov_avr_y)


def rmse(y, estimated):
    """
    Calculate the root mean square error term.

    Args:
        y: an 1-d pylab array with length N, representing the y-coordinates of
            the N sample points
        estimated: an 1-d pylab array of values estimated by the regression
            model

    Returns:
        a float for the root mean square error term
    """
    # TODO
    return float((((y-estimated)**2).sum()/len(y))**0.5)


def gen_std_devs(climate, multi_cities, years):
    """
    For each year in years, compute the standard deviation over the averaged yearly
    temperatures for each city in multi_cities. 

    Args:
        climate: instance of Climate
        multi_cities: the names of cities we want to use in our std dev calculation (list of str)
        years: the range of years to calculate standard deviation for (list of int)

    Returns:
        a pylab 1-d array of floats with length = len(years). Each element in
        this array corresponds to the standard deviation of the average annual 
        city temperatures for the given cities in a given year.
    """
    # TODO

    std_devs = []   # list to collect one std deviation value per year

    for year in years:   # loop through each year in the input list

        city_temps = []  # temporary list to hold yearly temperature arrays

        for city in multi_cities:   # loop through each city
            # get_yearly_temp returns an array of daily temps for that city in that year
            city_temps.append(
                climate.get_yearly_temp(city, year)
            )

        # convert list of arrays into a 2D NumPy array
        # shape: (#cities, #days_in_year)
        city_temps = pylab.array(city_temps)

        # average across cities for each day (axis=0 collapses the city dimension)
        # result: 1D array of daily national averages for that year
        avg_daily_temps = city_temps.mean(axis=0)

        # compute the standard deviation of those daily averages
        # this measures how much daily national temps fluctuate within that year
        std_devs.append(avg_daily_temps.std())

    # return as a NumPy array: one std deviation value per year
    return pylab.array(std_devs)


def evaluate_models_on_testing(x, y, models):
    """
    For each regression model, compute the RMSE for this model and plot the
    test data along with the model’s estimation.

    For the plots, you should plot data points (x,y) as blue dots and your best
    fit curve (aka model) as a red solid line. You should also label the axes
    of this figure appropriately and have a title reporting the following
    information:
        degree of your regression model,
        RMSE of your model evaluated on the given data points. 

        Args:`
            x: an 1-d pylab array with` length N, representing the x-coordinates of
            the N sample points
        y: an 1-d pylab array with length N, representing the y-coordinates of
            the N sample points
        models: a list containing the regression models you want to apply to
            your data. Each model is a pylab array storing the coefficients of
            a polynomial.

    Returns:
        None
    """
    # TODO

    for model in models:
        pylab.figure()
        pylab.plot(x, y, "bo", label="Actual values")

        estimated = pylab.polyval(model, x)
        deg = len(model) - 1
        error = rmse(y, estimated)

        if deg == 1:
            ratio = se_over_slope(x, y, estimated, model)
            pylab.plot(x, estimated, "r-", label="Linear fit")
            pylab.title(
                f"1st degree fit, SE/slope: {ratio:.4f}, rmse: {error:.4f}")
        else:
            pylab.plot(x, estimated, "r-", label=f"{deg} degree fit")
            pylab.title(f"Fit of degree {deg}, rmse: {error:.4f}")

        pylab.xlabel("Year")
        pylab.ylabel("Temperature")
        pylab.legend(loc="best")
        pylab.show()


if __name__ == '__main__':

    pass

    # Part A.4
    # TODO: replace this line with your code

    x1 = pylab.array(TRAINING_INTERVAL)
    y1 = pylab.array([climate.get_daily_temp(
        'NEW YORK', 1, 10, year) for year in x1])
    models1 = generate_models(x1, y1, [1])
    evaluate_models_on_training(x1, y1, models1)

    x2 = pylab.array(TRAINING_INTERVAL)
    y2 = pylab.array([climate.get_yearly_temp(
        "NEW YORK", year).mean() for year in x2])
    models2 = generate_models(x2, y2, [1])
    evaluate_models_on_training(x2, y2, models2)
    # Part B
    # TODO: replace this line with your code
    x3 = pylab.array(TRAINING_INTERVAL)
    y3 = gen_cities_avg(climate, CITIES, x3)
    models3 = generate_models(x3, y3, [1])
    evaluate_models_on_training(x3, y3, models3)

    # Part C
    # TODO: replace this line with your code
    x4 = pylab.array(TRAINING_INTERVAL)
    y = gen_cities_avg(climate, CITIES, x4)
    y4 = moving_average(y, 5)
    models4 = generate_models(x4, y4, [1])
    evaluate_models_on_training(x4, y4, models4)

    # Part D.2
    # TODO: replace this line with your code
    x5 = pylab.array(TESTING_INTERVAL)
    y = gen_cities_avg(climate, CITIES, x5)
    y5 = moving_average(y, 5)
    models5 = generate_models(x4, y4, [1, 2, 20])
    evaluate_models_on_testing(x5, y5, models5)
    # Part E
    # TODO: replace this line with your code

    stdv = gen_std_devs(climate, CITIES, TRAINING_INTERVAL)
    y6 = moving_average(stdv, 5)
    x6 = pylab.array(TRAINING_INTERVAL)
    model6 = generate_models(x6, y6, [1])
    evaluate_models_on_training(x6, y6, model6)
