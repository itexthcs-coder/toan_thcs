import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import re
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
import time
from datetime import datetime, timedelta


def bt_dang6_p2_b5_c9_hh8(self):
    # Dang 6: Duong thang song song voi mot canh tam giac
    m = random.choice([3, 6])
    ab, ac, bc = 3 * m, 4 * m, 5 * m
    ad = m
    ae = ac // 3
    ec = ac - ae
    de = bc // 3
    chuvi_ade = ad + ae + de

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,3);\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (4,0);\n"
        "\\coordinate (D) at ($(A)!0.333!(B)$);\n"
        "\\coordinate (E) at ($(A)!0.333!(C)$);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[left] {$D$};\n"
        "\\fill (E) circle (1pt) node[above right] {$E$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Trên cạnh $AB$ lấy điểm $D$ sao cho $AD = %s\\text{ cm}$, kẻ đường thẳng qua $D$ song song với $BC$ cắt $AC$ tại $E$ (như hình vẽ).\\"
        "%s" % (ab, ac, bc, ad, tikz_code)
    )

    nb_da_1_d = "\\True $\\triangle ADE \\backsim \\triangle ABC$ theo tỉ số đồng dạng $\\dfrac{1}{3}$"
    nb_da_1_s = "$\\triangle ADE \\backsim \\triangle ABC$ theo tỉ số đồng dạng $\\dfrac{1}{2}$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì $DE // BC$ nên $\\triangle ADE \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = \\dfrac{AD}{AB} = \\dfrac{%s}{%s} = \\dfrac{1}{3}$. Vậy phát biểu đúng." % (ad, ab)
    loigiai_nb_1_s = "Tỉ số đồng dạng của $\\triangle ADE$ và $\\triangle ABC$ là $\\dfrac{AD}{AB} = \\dfrac{%s}{%s} = \\dfrac{1}{3}$, không phải $\\dfrac{1}{2}$. Vậy phát biểu sai." % (ad, ab)

    th_da_1_d = "\\True Độ dài đoạn thẳng $EC$ bằng $%s\\text{ cm}$" % ec
    th_da_1_s = "Độ dài đoạn thẳng $EC$ bằng $%s\\text{ cm}$" % ae
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Từ $\\triangle ADE \\backsim \\triangle ABC$ suy ra $\\dfrac{AE}{AC} = \\dfrac{1}{3} \\Rightarrow AE = \\dfrac{%s}{3} = %s\\text{ cm}$. Do đó $EC = AC - AE = %s - %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (ac, ae, ac, ae, ec)
    loigiai_th_1_s = "Ta tính được $AE = \\dfrac{%s}{3} = %s\\text{ cm}$, suy ra $EC = %s - %s = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (ac, ae, ac, ae, ec, ae)

    vd_da_1_d = "\\True Chu vi của $\\triangle ADE$ bằng $%s\\text{ cm}$" % chuvi_ade
    vd_da_1_s = "Chu vi của $\\triangle ADE$ bằng $%s\\text{ cm}$" % (chuvi_ade + 3)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Chu vi $\\triangle ABC$ bằng $%s + %s + %s = %s\\text{ cm}$. Vì $\\triangle ADE \\backsim \\triangle ABC$ theo tỉ số $\\dfrac{1}{3}$ nên chu vi $\\triangle ADE$ bằng $\\dfrac{%s}{3} = %s\\text{ cm}$. Vậy phát biểu đúng." % (ab, ac, bc, ab + ac + bc, ab + ac + bc, chuvi_ade)
    loigiai_vd_1_s = "Chu vi $\\triangle ADE$ bằng $\\dfrac{1}{3}$ chu vi $\\triangle ABC$, tức là bằng $\\dfrac{%s + %s + %s}{3} = %s\\text{ cm}$. Vậy phát biểu sai." % (ab, ac, bc, chuvi_ade)

    vdc_da_1_d = "\\True Tứ giác $BDEC$ là hình thang vuông"
    vdc_da_1_s = "Tứ giác $BDEC$ là hình thang cân"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Ta có $AB^2 + AC^2 = %s^2 + %s^2 = %s = %s^2 = BC^2$. Theo định lí Pythagore đảo, $\\triangle ABC$ vuông tại $A$ nên $\\widehat{A} = 90^\\circ$. Vì $DE // BC$ và $\\widehat{DAB} = 90^\\circ$ nên tứ giác $BDEC$ là hình thang vuông. Vậy phát biểu đúng." % (ab, ac, ab**2 + ac**2, bc)
    loigiai_vdc_1_s = "Ta chứng minh được $\\triangle ABC$ vuông tại $A$ nên $BDEC$ là hình thang vuông tại $D$ và $B$, hai góc đáy $\\widehat{B}$ và $\\widehat{C}$ không bằng nhau (vì $AB \\neq AC$) nên không phải hình thang cân. Vậy phát biểu sai."

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    loigiai_nb_1 = loigiai_nb_1_d if '\\True' in nb_da_1 else loigiai_nb_1_s
    loigiai_th_1 = loigiai_th_1_d if '\\True' in th_da_1 else loigiai_th_1_s
    loigiai_vd_1 = loigiai_vd_1_d if '\\True' in vd_da_1 else loigiai_vd_1_s
    loigiai_vdc_1 = loigiai_vdc_1_d if '\\True' in vdc_da_1 else loigiai_vdc_1_s

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, [loigiai_nb_1]))
    combined_th = list(zip(list_th_1, [loigiai_th_1]))
    combined_vd = list(zip(list_vd_1, [loigiai_vd_1]))
    combined_vdc = list(zip(list_vdc_1, [loigiai_vdc_1]))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
