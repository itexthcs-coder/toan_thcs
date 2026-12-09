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

def bt_dang12_p2_b1_c6_ds7(self):
    # Dạng 12: So sánh hai tỉ số dựa vào tính chất tích chéo của tỉ lệ thức
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n = random.choice([6, 7, 8, 9, 11, 12])
        p1, q1 = n, n + 1
        p2, q2 = 2 * n, 2 * n + 1
        prod1 = p1 * q2
        prod2 = q1 * p2

        noidungcauhoi = (
            '''Cho bốn số hữu tỉ $a, b, c, d$ khác $0$ thỏa mãn $ad < bc$. Xét tính đúng sai của các khẳng định sau:'''
        )

        nb_da_1_d = '\\True Hai tỉ số $\\frac{a}{b}$ và $\\frac{c}{d}$ không lập thành một tỉ lệ thức'
        nb_da_1_s = 'Hai tỉ số $\\frac{a}{b}$ và $\\frac{c}{d}$ lập thành một tỉ lệ thức'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Nếu $\\frac{a}{b} = \\frac{c}{d}$ thì phải có $ad = bc$. Vì $ad < bc$ nên $ad \\neq bc$, do đó hai tỉ số $\\frac{a}{b}$ và $\\frac{c}{d}$ không bằng nhau và không lập thành một tỉ lệ thức.'''
        )

        th_da_1_d = '\\True Nếu $b$ và $d$ cùng dấu thì chia cả hai vế của $ad < bc$ cho tích $bd$ ta được $\\frac{a}{b} < \\frac{c}{d}$'
        th_da_1_s = 'Nếu $b$ và $d$ cùng dấu thì chia cả hai vế của $ad < bc$ cho tích $bd$ ta được $\\frac{a}{b} > \\frac{c}{d}$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Khi $b$ và $d$ cùng dấu thì tích $bd > 0$. Chia cả hai vế của bất đẳng thức $ad < bc$ cho số dương $bd$ thì bất đẳng thức giữ nguyên chiều: $\\frac{ad}{bd} < \\frac{bc}{bd} \\Rightarrow \\frac{a}{b} < \\frac{c}{d}$.'''
        )

        vd_da_1_d = '\\True Nếu $b < 0$ và $d > 0$ thì từ $ad < bc$ ta suy ra $\\frac{a}{b} > \\frac{c}{d}$'
        vd_da_1_s = 'Nếu $b < 0$ và $d > 0$ thì từ $ad < bc$ ta vẫn suy ra $\\frac{a}{b} < \\frac{c}{d}$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Khi $b < 0$ và $d > 0$ thì tích $bd < 0$. Chia cả hai vế của bất đẳng thức $ad < bc$ cho số âm $bd$ thì bất đẳng thức đổi chiều thành $\\frac{a}{b} > \\frac{c}{d}$.'''
        )

        vdc_da_1_d = '\\True Áp dụng tính chất trên, vì $%s \\cdot %s < %s \\cdot %s$ nên $\\frac{%s}{%s} < \\frac{%s}{%s}$' % (p1, q2, q1, p2, p1, q1, p2, q2)
        vdc_da_1_s = 'Áp dụng tính chất trên, vì $%s \\cdot %s < %s \\cdot %s$ nên $\\frac{%s}{%s} > \\frac{%s}{%s}$' % (p1, q2, q1, p2, p1, q1, p2, q2)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Ta có $%s \\cdot %s = %s$ và $%s \\cdot %s = %s$. Vì $%s < %s$ và các mẫu số $%s, %s$ đều dương nên $\\frac{%s}{%s} < \\frac{%s}{%s}$.'''
            % (p1, q2, prod1, q1, p2, prod2, prod1, prod2, q1, q2, p1, q1, p2, q2)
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
