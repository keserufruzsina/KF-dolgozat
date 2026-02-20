Feature: Number range check
  We want to know that the number is in the right range

Scenario Outline: Checking the number is in the range
    Given the number is "<number>"
    And mimimum of the range is "<minimum>"
    And maximum of the range is "<maximum>"
    When I check the number is in the range
    Then the result should be "<result>"

Examples:
| minimum | maximum | number | result |
| 0 | 100 | 50   | True |
| 0 | 100 | -5   | False |
| 0 | 100 | 150  | False |
| 0 | 100 | 0    | True |
| 0 | 100 | 2.5  | True |
| 0 | 100 | -100 | False |
| 0 | 100 | -1.5 | False |
| 0 | 100 | 100  | True |
