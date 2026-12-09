import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def fmt_vn(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return '-\\frac{%s}{%s}' % (abs(val.numerator), val.denominator)
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    if isinstance(val, Decimal):
        s = format(val.normalize(), 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def fmt_int_vn(n):
    s = f"{int(n):,}".replace(",", "\\,")
    return s

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang14_p2_b1_c6_ds7(self):
    # Dạng 14: Liên hệ tỉ lệ thức với hình học (Tỉ số độ dài đoạn thẳng, chu vi và diện tích)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m = random.choice([2, 3, 4])
        m_sq = m * m

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) rectangle (2.2,1.3);\n'
            '\\node at (1.1,0.65) {$H_1$};\n'
            '\\node[left] at (0,0.65) {$a$};\n'
            '\\node[below] at (1.1,0) {$b$};\n'
            '\\draw[line width=1pt] (3.4,0) rectangle (6.7,1.95);\n'
            '\\node at (5.05,0.975) {$H_2$};\n'
            '\\node[left] at (3.4,0.975) {$c$};\n'
            '\\node[below] at (5.05,0) {$d$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        )

        noidungcauhoi = (
            '''Cho hai hình chữ nhật $H_1$ và $H_2$ như hình vẽ dưới đây. Hình $H_1$ có chiều rộng $a$, chiều dài $b$; hình $H_2$ có chiều rộng $c$, chiều dài $d$ ($a, b, c, d > 0$). Biết kích thước của hai hình chữ nhật lập thành tỉ lệ thức $\\frac{a}{b} = \\frac{c}{d}$.\n%sXét tính đúng sai của các khẳng định sau:'''
            % tikz_code
        )

        nb_da_1_d = '\\True Tỉ số giữa chiều rộng của $H_1$ và chiều rộng của $H_2$ bằng tỉ số giữa chiều dài của $H_1$ và chiều dài của $H_2$'
        nb_da_1_s = 'Tỉ số giữa chiều rộng của $H_1$ và chiều rộng của $H_2$ bằng tích chiều dài của hai hình'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Từ tỉ lệ thức $\\frac{a}{b} = \\frac{c}{d}$, đổi chỗ hai trung tỉ $b$ và $c$ ta được $\\frac{a}{c} = \\frac{b}{d}$. Vậy tỉ số hai chiều rộng bằng tỉ số hai chiều dài.'''
        )

        th_da_1_d = '\\True Nếu chiều rộng của $H_2$ gấp $%s$ lần chiều rộng của $H_1$ thì chiều dài của $H_2$ cũng gấp $%s$ lần chiều dài của $H_1$' % (m, m)
        th_da_1_s = 'Nếu chiều rộng của $H_2$ gấp $%s$ lần chiều rộng của $H_1$ thì chiều dài của $H_2$ gấp $%s$ lần chiều dài của $H_1$' % (m, m_sq)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Khi $c = %sa$, thay vào $\\frac{a}{c} = \\frac{b}{d}$ ta được $\\frac{a}{%sa} = \\frac{b}{d} \\Rightarrow \\frac{1}{%s} = \\frac{b}{d} \\Rightarrow d = %sb$.'''
            % (m, m, m, m)
        )

        vd_da_1_d = '\\True Tỉ số diện tích của $H_1$ và $H_2$ bằng $\\left(\\frac{a}{c}\\right)^2$'
        vd_da_1_s = 'Tỉ số diện tích của $H_1$ và $H_2$ bằng $\\frac{a}{c}$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Tỉ số diện tích của $H_1$ và $H_2$ là $\\frac{S_1}{S_2} = \\frac{a \\cdot b}{c \\cdot d} = \\frac{a}{c} \\cdot \\frac{b}{d}$. Vì $\\frac{b}{d} = \\frac{a}{c}$ nên $\\frac{S_1}{S_2} = \\frac{a}{c} \\cdot \\frac{a}{c} = \\left(\\frac{a}{c}\\right)^2$.'''
        )

        vdc_da_1_d = '\\True Tỉ số chu vi của $H_1$ và $H_2$ bằng $\\frac{b}{d}$'
        vdc_da_1_s = 'Tỉ số chu vi của $H_1$ và $H_2$ bằng $\\frac{b}{2d}$'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Đặt $\\frac{a}{c} = \\frac{b}{d} = k \\Rightarrow a = kc$ và $b = kd$. Tỉ số chu vi của $H_1$ và $H_2$ là $\\frac{2(a + b)}{2(c + d)} = \\frac{kc + kd}{c + d} = \\frac{k(c + d)}{c + d} = k = \\frac{b}{d}$.'''
        )

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            if 1 <= count_true_answers([nb_da_1, th_da_1, vd_da_1, vdc_da_1]) <= 3:
                break

        combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
        combined_th = list(zip([th_da_1], [loigiai_th_1]))
        combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
        combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))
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
