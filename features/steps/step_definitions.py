from behave import given, when, then
from src.number_range import number_range

@given('the number is "{number:g}"')
def the_number_is(context, number):
    context.number = float(number)

@given('mimimum of the range is "{minimum:g}"')
def the_minimum_is(context, minimum):
    context.minimum = float(minimum)

@given('maximum of the range is "{maximum:g}"')
def the_maximum_is(context, maximum):
    context.maximum = float(maximum)

@when("I check the number is in the range")
def I_check_the_number_is_in_the_range(context):
    context.actual_answer = number_range(context.number, context.minimum, context.maximum)

@then('the result should be "{result}"')
def step_then_i_should_be_told(context, result):
    assert context.actual_answer == result, \
        f"Expected '{result}', but got '{context.actual_answer}'"