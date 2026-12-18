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

def bt_dang15_p4_b5_c9_hh7(self):
    k = random.randint(4, 12)
    P = 6 * k
    alpha = random.randint(44, 78)
    obc = 90 - alpha
    boc = 2 * alpha

    noidungcauhoi = (
        '''Cho $\\Delta ABC$ nhọn có $O$ là giao điểm ba đường trung trực nằm bên trong tam giác.
\\begin{enumEX}[a)]{1}
\\item Đặt $\\widehat{OAB} = x, \\widehat{OAC} = y, \\widehat{OBC} = z$. Hãy chứng minh $x + y + z = 90^\\circ$ và từ đó suy ra $\\widehat{BOC} = 2\\widehat{BAC}$.
\\item Biết $\\widehat{BAC} = %s^\\circ$ và chu vi $\\Delta ABC$ bằng $%s\\text{ cm}$. Hãy tính số đo $\\widehat{OBC}, \\widehat{BOC}$ và chứng minh $OA > %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(alpha), str(P), str(k))
    )
    loigiai = (
        '''\\begin{enumEX}[a)]{1}
\\item Vì $O$ là giao điểm ba đường trung trực nên $OA = OB = OC$, suy ra $\\Delta OAB, \\Delta OAC, \\Delta OBC$ đều cân tại $O$.\\\\
Do đó $\\widehat{OBA} = \\widehat{OAB} = x$, $\\widehat{OCA} = \\widehat{OAC} = y$, $\\widehat{OCB} = \\widehat{OBC} = z$.\\\\
Tổng ba góc trong $\\Delta ABC$ là $2(x + y + z) = 180^\\circ \\Rightarrow x + y + z = 90^\\circ$.\\\\
Vì $O$ nằm trong $\\Delta ABC$ nên $\\widehat{BAC} = x + y$, suy ra $z = 90^\\circ - \\widehat{BAC}$.\\\\
Trong $\\Delta OBC$, $\\widehat{BOC} = 180^\\circ - 2z = 180^\\circ - 2(90^\\circ - \\widehat{BAC}) = 2\\widehat{BAC}$.
\\item Thay $\\widehat{BAC} = %s^\\circ$, ta được $\\widehat{OBC} = z = 90^\\circ - %s^\\circ = %s^\\circ$ và $\\widehat{BOC} = 2 \\cdot %s^\\circ = %s^\\circ$.\\\\
Áp dụng bất đẳng thức tam giác cho $\\Delta OAB, \\Delta OBC, \\Delta OCA$: $OA + OB > AB$, $OB + OC > BC$, $OC + OA > CA$.\\\\
Cộng lại ta có $2(OA + OB + OC) > %s$, mà $OA = OB = OC$ nên $6 \\cdot OA > %s \\Rightarrow OA > %s\\text{ cm}$.
\\end{enumEX}'''
        % (str(alpha), str(alpha), str(obc), str(alpha), str(boc), str(P), str(P), str(k))
    )
    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
