# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def fmt_num(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ("%.6f" % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Rational) or isinstance(val, frac):
        if val.denominator == 1:
            return str(val.numerator)
        return "\\dfrac{%s}{%s}" % (val.numerator, val.denominator)
    return str(val)

def bt_dang8_p4_b4_c9_hh7(self):
    alpha = random.randrange(36, 88, 4)
    beta = random.randint(28, 180 - alpha - 24)
    bic = 90 + alpha // 2
    gamma = 180 - alpha - beta
    adc = beta + alpha // 2
    bid = alpha // 2 + beta // 2 if beta % 2 == 0 else None
    if beta % 2 != 0:
        beta += 1
        gamma = 180 - alpha - beta
        adc = beta + alpha // 2
        bid = alpha // 2 + beta // 2

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ có giao điểm ba đường phân giác là $I$, tia $AI$ cắt cạnh $BC$ tại $D$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh rằng $\\widehat{BIC} = 90^\\circ + \\dfrac{\\widehat{BAC}}{2}$, từ đó suy ra $\\widehat{BIC}$ luôn là góc tù.
\\item Cho biết $\\widehat{BAC} = %s^\\circ$ và $\\widehat{ABC} = %s^\\circ$. Hãy tính số đo các góc $\\widehat{BIC}$, $\\widehat{ADC}$ và $\\widehat{BID}$.
\\end{enumEX}'''
        % (str(alpha), str(beta))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Trong $\\Delta ABC$, ta có $\\widehat{ABC} + \\widehat{ACB} = 180^\\circ - \\widehat{BAC}$.\\\\
Vì $BI, CI$ là các tia phân giác của $\\widehat{ABC}$ và $\\widehat{ACB}$ nên $\\widehat{IBC} + \\widehat{ICB} = \\dfrac{\\widehat{ABC} + \\widehat{ACB}}{2} = 90^\\circ - \\dfrac{\\widehat{BAC}}{2}$.\\\\
Xét $\\Delta IBC$, ta có $\\widehat{BIC} = 180^\\circ - \\left(\\widehat{IBC} + \\widehat{ICB}\\right) = 180^\\circ - \\left(90^\\circ - \\dfrac{\\widehat{BAC}}{2}\\right) = 90^\\circ + \\dfrac{\\widehat{BAC}}{2}$.\\\\
Vì $\\widehat{BAC} > 0^\\circ$ nên $\\widehat{BIC} > 90^\\circ$, đồng thời $\\widehat{BAC} < 180^\\circ$ nên $\\widehat{BIC} < 180^\\circ$. Vậy $\\widehat{BIC}$ luôn là góc tù.
\\item Với $\\widehat{BAC} = %s^\\circ$ và $\\widehat{ABC} = %s^\\circ$:
\\begin{itemize}
\\item $\\widehat{BIC} = 90^\\circ + \\dfrac{%s^\\circ}{2} = %s^\\circ$.
\\item $\\widehat{BAD} = \\dfrac{1}{2}\\widehat{BAC} = %s^\\circ$. Xét $\\Delta ABD$, góc ngoài $\\widehat{ADC}$ bằng $\\widehat{ABD} + \\widehat{BAD} = %s^\\circ + %s^\\circ = %s^\\circ$.
\\item $\\widehat{IBA} = \\dfrac{1}{2}\\widehat{ABC} = %s^\\circ$. Góc ngoài tại đỉnh $I$ của $\\Delta AIB$ là $\\widehat{BID} = \\widehat{IAB} + \\widehat{IBA} = %s^\\circ + %s^\\circ = %s^\\circ$.
\\end{itemize}
\\end{enumEX}'''
        % (str(alpha), str(beta), str(alpha), str(bic), str(alpha // 2), str(beta), str(alpha // 2), str(adc), str(beta // 2), str(alpha // 2), str(beta // 2), str(bid))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
