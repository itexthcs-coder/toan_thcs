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


def bt_dang19_p2_b5_c9_hh8(self):
    # Dang 19: Ung dung thuc te trong xay dung va thiet ke doc cau thang
    h_cao, l_ngang, l_nghieng = random.choice([(3, 4, 5), (6, 8, 10)])
    d1 = l_ngang // 4
    h1_100 = h_cao * 25
    h1_str = "%s,%s" % (h1_100 // 100, str(h1_100 % 100).rstrip("0"))
    h2_100 = h_cao * 75
    h2_str = "%s,%s" % (h2_100 // 100, str(h2_100 % 100).rstrip("0"))
    d2 = 3 * d1

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (4.8,0);\n"
        "\\coordinate (C) at (4.8,3.6);\n"
        "\\coordinate (D) at (1.2,0);\n"
        "\\coordinate (E) at (1.2,0.9);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E);\n"
        "\\draw[line width=1pt] (4.8,0.25)--(4.55,0.25)--(4.55,0);\n"
        "\\draw[line width=1pt] (1.2,0.25)--(0.95,0.25)--(0.95,0);\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below right] {$B$};\n"
        "\\fill (C) circle (1pt) node[above right] {$C$};\n"
        "\\fill (D) circle (1pt) node[below] {$D$};\n"
        "\\fill (E) circle (1pt) node[above left] {$E$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Một cầu thang thẳng $AC$ nối từ chân cầu thang $A$ trên sàn tầng 1 lên đỉnh $C$ trên sàn tầng 2 có độ cao thẳng đứng $BC = %s\\text{ m}$ và hình chiếu ngang trên mặt sàn $AB = %s\\text{ m}$. Ở vị trí $D$ cách chân cầu thang $A$ một khoảng $AD = %s\\text{ m}$, người ta lắp một thanh trụ thẳng đứng $DE$ chống đỡ gầm cầu thang (như hình vẽ).\\"
        "%s" % (h_cao, l_ngang, d1, tikz_code)
    )

    nb_da_1_d = "\\True Tam giác $ADE$ đồng dạng với tam giác $ABC$ theo trường hợp góc -- góc (g.g)"
    nb_da_1_s = "Tam giác $ADE$ đồng dạng với tam giác $ACB$ theo trường hợp góc -- góc (g.g)"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Hai tam giác vuông $ADE$ (vuông tại $D$) và $ABC$ (vuông tại $B$) có góc nhọn $\\widehat{A}$ chung nên $\\triangle ADE \\backsim \\triangle ABC$ (g.g). Vậy phát biểu đúng."
    loigiai_nb_1_s = "Đỉnh góc vuông $D$ tương ứng với đỉnh góc vuông $B$, nên phải viết đúng thứ tự đỉnh là $\\triangle ADE \\backsim \\triangle ABC$, không phải $\\triangle ACB$. Vậy phát biểu sai."

    th_da_1_d = "\\True Chiều dài mặt nghiêng $AC$ của cầu thang là $%s\\text{ m}$" % l_nghieng
    th_da_1_s = "Chiều dài mặt nghiêng $AC$ của cầu thang là $%s\\text{ m}$" % (h_cao + l_ngang)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Áp dụng định lí Pythagore cho $\\triangle ABC$ vuông tại $B$, ta có $AC = \\sqrt{AB^2 + BC^2} = \\sqrt{%s^2 + %s^2} = %s\\text{ m}$. Vậy phát biểu đúng." % (l_ngang, h_cao, l_nghieng)
    loigiai_th_1_s = "Theo định lí Pythagore, $AC = \\sqrt{%s^2 + %s^2} = %s\\text{ m} \\neq %s\\text{ m}$. Vậy phát biểu sai." % (l_ngang, h_cao, l_nghieng, h_cao + l_ngang)

    vd_da_1_d = "\\True Chiều cao của thanh trụ chống đỡ $DE$ là $%s\\text{ m}$" % h1_str
    vd_da_1_s = "Chiều cao của thanh trụ chống đỡ $DE$ là $%s\\text{ m}$" % h2_str
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Từ $\\triangle ADE \\backsim \\triangle ABC$ suy ra $\\dfrac{DE}{BC} = \\dfrac{AD}{AB} = \\dfrac{%s}{%s} = \\dfrac{1}{4} \\Rightarrow DE = \\dfrac{%s}{4} = %s\\text{ m}$. Vậy phát biểu đúng." % (d1, l_ngang, h_cao, h1_str)
    loigiai_vd_1_s = "Ta có $DE = \\dfrac{AD}{AB} \\cdot BC = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ m} \\neq %s\\text{ m}$. Vậy phát biểu sai." % (d1, l_ngang, h_cao, h1_str, h2_str)

    vdc_da_1_d = "\\True Nếu muốn lắp thêm một thanh trụ thứ hai cao $%s\\text{ m}$ thì phải đặt cách chân cầu thang $A$ theo phương ngang một khoảng $%s\\text{ m}$" % (h2_str, d2)
    vdc_da_1_s = "Nếu muốn lắp thêm một thanh trụ thứ hai cao $%s\\text{ m}$ thì phải đặt cách chân cầu thang $A$ theo phương ngang một khoảng $%s\\text{ m}$" % (h2_str, 2)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Gọi $x$ là khoảng cách từ chân cầu thang $A$ đến chân trụ thứ hai. Theo tính chất tam giác đồng dạng: $\\dfrac{x}{%s} = \\dfrac{%s}{%s} = \\dfrac{3}{4} \\Rightarrow x = \\dfrac{3}{4} \\cdot %s = %s\\text{ m}$. Vậy phát biểu đúng." % (l_ngang, h2_str, h_cao, l_ngang, d2)
    loigiai_vdc_1_s = "Khoảng cách cần tìm là $x = \\dfrac{%s}{%s} \\cdot %s = %s\\text{ m}$. Vậy phát biểu sai." % (h2_str, h_cao, l_ngang, d2)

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
