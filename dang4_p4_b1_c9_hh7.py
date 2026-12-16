# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor, QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP

def fmt_num(val):
    if isinstance(val, Decimal):
        if val == 0:
            return '0'
        s = format(val, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, float):
        s = ('%g' % round(val, 6))
        if s.endswith('.0'):
            s = s[:-2]
        return s.replace('.', ',')
    if isinstance(val, (Rational, frac)):
        if val.denominator == 1:
            return str(val.numerator)
        return '\\dfrac{%s}{%s}' % (val.numerator, val.denominator)
    return str(val)

def bt_dang4_p4_b1_c9_hh7(self):
    kind = random.choice(['acute', 'obtuse'])
    if kind == 'acute':
        alpha = random.choice([48, 56, 68, 76, 82])
        # TH1: A = alpha -> B = C = (180 - alpha)/2
        b1 = (180 - alpha) // 2
        cmp1 = 'BC < AB = AC' if alpha < b1 else 'BC > AB = AC'
        word1 = 'cạnh đáy $BC$ nhỏ hơn cạnh bên $AB, AC$' if alpha < b1 else 'cạnh đáy $BC$ lớn hơn cạnh bên $AB, AC$'
        # TH2: B = C = alpha -> A = 180 - 2*alpha
        a2 = 180 - 2 * alpha
        cmp2 = 'BC > AB = AC' if a2 > alpha else 'BC < AB = AC'
        word2 = 'cạnh đáy $BC$ lớn hơn cạnh bên $AB, AC$' if a2 > alpha else 'cạnh đáy $BC$ nhỏ hơn cạnh bên $AB, AC$'

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có một góc bằng $%s^{\\circ}$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Tính số đo các góc còn lại của $\\Delta ABC$ (xét tất cả các trường hợp có thể xảy ra).\n'
            '\\item Trong mỗi trường hợp ở câu a), hãy so sánh độ dài cạnh bên và cạnh đáy của $\\Delta ABC$.\n'
            '\\end{enumEX}'
            % alpha
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $\\Delta ABC$ cân tại $A$ nên $\\widehat{B} = \\widehat{C}$ và $\\widehat{A} + 2\\widehat{B} = 180^{\\circ}$. Vì $%s^{\\circ} < 90^{\\circ}$ nên có hai trường hợp:\\\\\n'
            '\\textit{Trường hợp 1:} $\\widehat{A} = %s^{\\circ}$. Khi đó $\\widehat{B} = \\widehat{C} = \\dfrac{180^{\\circ} - %s^{\\circ}}{2} = %s^{\\circ}$.\\\\\n'
            '\\textit{Trường hợp 2:} $\\widehat{B} = \\widehat{C} = %s^{\\circ}$. Khi đó $\\widehat{A} = 180^{\\circ} - 2 \\cdot %s^{\\circ} = %s^{\\circ}$.\n'
            '\\item Áp dụng định lí quan hệ giữa góc và cạnh đối diện trong $\\Delta ABC$:\\\\\n'
            'Ở \\textit{Trường hợp 1}: $\\widehat{A} = %s^{\\circ}$ và $\\widehat{B} = \\widehat{C} = %s^{\\circ}$, suy ra %s (hay $%s$).\\\\\n'
            'Ở \\textit{Trường hợp 2}: $\\widehat{A} = %s^{\\circ}$ và $\\widehat{B} = \\widehat{C} = %s^{\\circ}$, suy ra %s (hay $%s$).\n'
            '\\end{enumEX}'
            % (alpha, alpha, alpha, b1, alpha, alpha, a2,
               alpha, b1, word1, cmp1,
               a2, alpha, word2, cmp2)
        )
    else:
        alpha = random.choice([96, 104, 112, 124])
        b1 = (180 - alpha) // 2

        noidungcauhoi = (
            'Cho tam giác $ABC$ cân tại $A$ có một góc bằng $%s^{\\circ}$.\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Giải thích vì sao góc có số đo $%s^{\\circ}$ bắt buộc phải là góc ở đỉnh $A$, từ đó tính $\\widehat{B}$ và $\\widehat{C}$.\n'
            '\\item So sánh độ dài cạnh đáy $BC$ với các cạnh bên $AB, AC$ của tam giác đó.\n'
            '\\end{enumEX}'
            % (alpha, alpha)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Trong một tam giác không thể có hai góc tù (vì tổng hai góc tù lớn hơn $180^{\\circ}$). Do $\\Delta ABC$ cân tại $A$ nên $\\widehat{B} = \\widehat{C}$, suy ra $\\widehat{B}$ và $\\widehat{C}$ đều là góc nhọn.\\\\\n'
            'Vậy góc tù có số đo $%s^{\\circ}$ bắt buộc là góc ở đỉnh $\\widehat{A}$.\\\\\n'
            'Từ đó $\\widehat{B} = \\widehat{C} = \\dfrac{180^{\\circ} - %s^{\\circ}}{2} = %s^{\\circ}$.\n'
            '\\item Vì $\\widehat{A} = %s^{\\circ} > %s^{\\circ} = \\widehat{B} = \\widehat{C}$ (hoặc vì $\\widehat{A}$ là góc tù), nên cạnh đối diện với góc $A$ là $BC$ lớn hơn hai cạnh bên, tức là $BC > AB = AC$.\n'
            '\\end{enumEX}'
            % (alpha, alpha, b1, alpha, b1)
        )

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
