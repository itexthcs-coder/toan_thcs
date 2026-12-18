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

def bt_dang11_p4_b5_c9_hh7(self):
    alpha = random.randrange(36, 118, 2)
    gB = 90 - alpha // 2

    noidungcauhoi = (
        '''Cho $\\Delta ABC$, kẻ tia phân giác $At$ của góc ngoài $\\widehat{BAx}$ (với $Ax$ là tia đối của tia $AC$). Biết đường thẳng chứa tia $At$ song song với $BC$.
\\begin{enumEX}[a)]{1}
\\item Chứng minh $\\Delta ABC$ cân tại $A$ và đường cao $AM$ ($M \\in BC$) đồng thời là đường trung trực của cạnh $BC$.
\\item Biết $\\widehat{BAC} = %s^\\circ$, hãy tính số đo các góc $\\widehat{ABC}, \\widehat{ACB}, \\widehat{BAt}$ và giải thích vì sao giao điểm ba đường trung trực $O$ của $\\Delta ABC$ nằm trên đường thẳng $AM$.
\\end{enumEX}'''
        % str(alpha)
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $At // BC$ nên $\\widehat{BAt} = \\widehat{ABC}$ (hai góc so le trong) và $\\widehat{xAt} = \\widehat{ACB}$ (hai góc đồng vị).\\\\
Do $At$ là tia phân giác của $\\widehat{BAx}$ nên $\\widehat{BAt} = \\widehat{xAt}$, suy ra $\\widehat{ABC} = \\widehat{ACB}$.\\\\
Vậy $\\Delta ABC$ cân tại $A$. Khi đó đường cao $AM$ xuất phát từ đỉnh cân $A$ ($\\Delta ABM = \\Delta ACM$ theo trường hợp cạnh huyền -- cạnh góc vuông) nên $MB = MC$ và $AM \\perp BC$, tức $AM$ là đường trung trực của $BC$.
\\item Trong $\\Delta ABC$ cân tại $A$ có $\\widehat{BAC} = %s^\\circ$ nên $\\widehat{ABC} = \\widehat{ACB} = \\dfrac{180^\\circ - %s^\\circ}{2} = %s^\\circ$.\\\\
Vì $\\widehat{BAt} = \\widehat{ABC}$ (so le trong) nên $\\widehat{BAt} = %s^\\circ$.\\\\
Vì giao điểm $O$ của ba đường trung trực của $\\Delta ABC$ phải nằm trên đường trung trực của cạnh $BC$, mà $AM$ là đường trung trực của $BC$ nên $O$ nằm trên đường thẳng $AM$.
\\end{enumEX}'''
        % (str(alpha), str(alpha), str(gB), str(gB))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
