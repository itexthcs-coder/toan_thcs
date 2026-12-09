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

def bt_dang8_p2_b1_c6_ds7(self):
    # Dạng 8: Tìm x khi biến xuất hiện ở hai biểu thức bậc nhất khác nhau (x + a)/(x - b) = p/q
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        configs = [
            (2, 1, 5, 2, 3),
            (3, 2, 7, 2, 4),
            (1, 2, 5, 2, 4),
            (4, 1, 3, 2, 11),
            (5, 1, 4, 3, 19),
            (1, 1, 3, 2, 5),
        ]
        a, b, p, q, x_ans = random.choice(configs)
        diff_pq = p - q
        rhs_sum = q * a + p * b
        num_left = x_ans + a
        den_left = x_ans - b

        noidungcauhoi = (
            '''Xét tỉ lệ thức $\\frac{x + %s}{x - %s} = \\frac{%s}{%s}$ (với $x \\neq %s$). Xét tính đúng sai của các khẳng định sau:'''
            % (a, b, p, q, b)
        )

        nb_da_1_d = '\\True Từ tỉ lệ thức đã cho suy ra $%s(x + %s) = %s(x - %s)$' % (q, a, p, b)
        nb_da_1_s = 'Từ tỉ lệ thức đã cho suy ra $%s(x + %s) = %s(x - %s)$' % (p, a, q, b)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Áp dụng tính chất cơ bản của tỉ lệ thức $\\frac{x + %s}{x - %s} = \\frac{%s}{%s}$, ta nhân chéo được $%s(x + %s) = %s(x - %s)$.'''
            % (a, b, p, q, q, a, p, b)
        )

        th_da_1_d = '\\True Khai triển và thu gọn đẳng thức tích trên ta được $%sx = %s$' % (diff_pq, rhs_sum)
        th_da_1_s = 'Khai triển và thu gọn đẳng thức tích trên ta được $%sx = %s$' % (diff_pq, abs(p * b - q * a))
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Ta có $%s(x + %s) = %s(x - %s) \\Rightarrow %sx + %s = %sx - %s \\Rightarrow %sx - %sx = %s + %s \\Rightarrow %sx = %s$.'''
            % (q, a, p, b, q, q * a, p, p * b, p, q, q * a, p * b, diff_pq, rhs_sum)
        )

        vd_da_1_d = '\\True Giá trị $x = %s$ thỏa mãn điều kiện xác định và là nghiệm duy nhất của bài toán' % x_ans
        vd_da_1_s = 'Giá trị $x = %s$ là nghiệm của bài toán đã cho' % (x_ans + 2)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Từ $%sx = %s \\Rightarrow x = \\frac{%s}{%s} = %s$. Vì $%s \\neq %s$ nên $x = %s$ thỏa mãn điều kiện xác định và là nghiệm duy nhất.'''
            % (diff_pq, rhs_sum, rhs_sum, diff_pq, x_ans, x_ans, b, x_ans)
        )

        vdc_da_1_d = '\\True Khi thay $x = %s$ vào vế trái, tỉ số nhận được rút gọn thành $\\frac{%s}{%s}$' % (x_ans, p, q)
        vdc_da_1_s = 'Khi thay $x = %s$ vào vế trái, tử số và mẫu số lần lượt bằng $%s$ và $%s$' % (x_ans, p, q)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Thay $x = %s$ vào vế trái ta được $\\frac{%s + %s}{%s - %s} = \\frac{%s}{%s} = \\frac{%s}{%s}$ (đúng bằng vế phải).'''
            % (x_ans, x_ans, a, x_ans, b, num_left, den_left, p, q)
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
