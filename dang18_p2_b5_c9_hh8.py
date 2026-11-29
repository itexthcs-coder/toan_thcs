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


def bt_dang18_p2_b5_c9_hh8(self):
    # Dang 18: Ung dung thuc te do chieu cao cay bang guong phang
    k = random.choice([6, 8, 10])
    cd_10 = 15
    bc_10 = cd_10 * k
    bc_str = "%s,%s" % (bc_10 // 10, bc_10 % 10) if bc_10 % 10 != 0 else str(bc_10 // 10)
    ed_10 = random.choice([14, 15, 16])
    ed_str = "%s,%s" % (ed_10 // 10, ed_10 % 10)
    ab_10 = ed_10 * k
    ab_str = "%s,%s" % (ab_10 // 10, ab_10 % 10) if ab_10 % 10 != 0 else str(ab_10 // 10)

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (A) at (0,3);\n"
        "\\coordinate (C) at (3.6,0);\n"
        "\\coordinate (D) at (4.8,0);\n"
        "\\coordinate (E) at (4.8,1);\n"
        "\\draw[line width=1pt] (B)--(D) (B)--(A) (D)--(E) (A)--(C) (C)--(E);\n"
        "\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n"
        "\\draw[line width=1pt] (4.8,0.25)--(4.55,0.25)--(4.55,0);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below] {$C$};\n"
        "\\fill (D) circle (1pt) node[below right] {$D$};\n"
        "\\fill (E) circle (1pt) node[above right] {$E$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Để đo chiều cao của một cây cổ thụ $AB$ mọc thẳng đứng trên sân trường, bạn Nam đặt một chiếc gương phẳng nằm ngửa trên mặt đất tại điểm $C$ cách gốc cây $B$ một khoảng $%s\\text{ m}$. Nam lùi ra xa gương theo đường thẳng $BC$ đến vị trí $D$ cách gương $1,5\\text{ m}$ thì nhìn thấy ngọn cây $A$ trong gương. Biết khoảng cách từ mắt $E$ của Nam đến mặt đất là $%s\\text{ m}$ và góc tới bằng góc phản xạ $\\widehat{ACB} = \\widehat{ECD}$ (như hình vẽ).\\"
        "%s" % (bc_str, ed_str, tikz_code)
    )

    nb_da_1_d = "\\True Mô hình bài toán tạo ra hai tam giác đồng dạng là $\\triangle ABC \\backsim \\triangle EDC$"
    nb_da_1_s = "Mô hình bài toán tạo ra hai tam giác đồng dạng là $\\triangle ABC \\backsim \\triangle ECD$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Hai tam giác vuông $ABC$ (vuông tại $B$) và $EDC$ (vuông tại $D$) có $\\widehat{ACB} = \\widehat{ECD}$ nên $\\triangle ABC \\backsim \\triangle EDC$ (g.g). Vậy phát biểu đúng."
    loigiai_nb_1_s = "Vì $\\widehat{B} = \\widehat{D} = 90^\\circ$ và $\\widehat{ACB} = \\widehat{ECD}$ nên đỉnh $B$ tương ứng với $D$ và $C$ tương ứng với $C$. Do đó $\\triangle ABC \\backsim \\triangle EDC$, không phải $\\triangle ECD$. Vậy phát biểu sai."

    th_da_1_d = "\\True Tỉ số giữa chiều cao cây và chiều cao tầm mắt bạn Nam bằng $%s$" % k
    th_da_1_s = "Tỉ số giữa chiều cao cây và chiều cao tầm mắt bạn Nam bằng $\\dfrac{1}{%s}$" % k
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Từ $\\triangle ABC \\backsim \\triangle EDC$ suy ra $\\dfrac{AB}{ED} = \\dfrac{BC}{DC} = \\dfrac{%s}{1,5} = %s$. Vậy phát biểu đúng." % (bc_str, k)
    loigiai_th_1_s = "Tỉ số $\\dfrac{AB}{ED} = \\dfrac{BC}{DC} = \\dfrac{%s}{1,5} = %s$, không phải $\\dfrac{1}{%s}$. Vậy phát biểu sai." % (bc_str, k, k)

    vd_da_1_d = "\\True Chiều cao của cây cổ thụ là $%s\\text{ m}$" % ab_str
    vd_da_1_s = "Chiều cao của cây cổ thụ là $%s\\text{ m}$" % (ab_10 // 10 + 2)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Ta có $\\dfrac{AB}{ED} = %s \\Rightarrow AB = %s \\cdot %s = %s\\text{ m}$. Vậy phát biểu đúng." % (k, k, ed_str, ab_str)
    loigiai_vd_1_s = "Chiều cao cây cổ thụ là $AB = %s \\cdot %s = %s\\text{ m}$. Vậy phát biểu sai." % (k, ed_str, ab_str)

    vdc_da_1_d = "\\True Nếu một bạn cao hơn (tầm mắt $1,8\\text{ m}$) muốn nhìn thấy ngọn cây tại vị trí gương $C$ cũ thì cần đứng cách gương xa hơn $1,5\\text{ m}$"
    vdc_da_1_s = "Nếu một bạn cao hơn (tầm mắt $1,8\\text{ m}$) muốn nhìn thấy ngọn cây tại vị trí gương $C$ cũ thì cần đứng cách gương gần hơn $1,5\\text{ m}$"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Khi vị trí gương $C$ và chiều cao cây $AB$ không đổi thì tỉ số $\\dfrac{DC}{ED} = \\dfrac{BC}{AB} = \\dfrac{1}{%s}$ không đổi. Do đó $DC = \\dfrac{ED}{%s}$, khi tầm mắt $ED$ tăng từ $%s\\text{ m}$ lên $1,8\\text{ m}$ thì khoảng cách $DC$ cũng tăng lên (lớn hơn $1,5\\text{ m}$). Vậy phát biểu đúng." % (k, k, ed_str)
    loigiai_vdc_1_s = "Vì $DC = \\dfrac{BC}{AB} \\cdot ED$ tỉ lệ thuận với tầm mắt $ED$ nên khi $ED$ tăng lên $1,8\\text{ m}$ thì khoảng cách $DC$ phải lớn hơn $1,5\\text{ m}$. Vậy phát biểu sai."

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
