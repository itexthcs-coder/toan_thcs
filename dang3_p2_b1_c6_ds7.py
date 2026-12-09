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

def bt_dang3_p2_b1_c6_ds7(self):
    # Dạng 3: Lập các tỉ lệ thức từ đẳng thức tích chứa số âm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        m = random.choice([2, 3, 4])
        p = random.choice([3, 5, 6, 7, 8, 9])
        q = random.choice([2, 3, 4, 5])
        while p == q * m or p == q:
            q = random.choice([2, 3, 4, 5])
        a = -p
        b = q * m
        c = -p * m
        d = q

        noidungcauhoi = (
            '''Cho đẳng thức tích $(%s) \\cdot %s = (%s) \\cdot %s$. Xét tính đúng sai của các khẳng định sau:'''
            % (a, b, c, d)
        )

        nb_da_1_d = '\\True Tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{%s}$ được suy ra từ đẳng thức đã cho' % (a, c, d, b)
        nb_da_1_s = 'Tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{%s}$ được suy ra từ đẳng thức đã cho' % (a, b, c, d)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Từ đẳng thức $(%s) \\cdot %s = (%s) \\cdot %s$, chia cả hai vế cho tích $(%s) \\cdot %s$ ta được tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{%s}$ (vì tích chéo $(%s) \\cdot %s = (%s) \\cdot %s$).'''
            % (a, b, c, d, c, b, a, c, d, b, a, b, c, d)
        )

        th_da_1_d = '\\True Nếu viết tỉ lệ thức có tử số vế trái là $%s$ và mẫu số vế phải là $%s$ thì ta được $\\frac{%s}{%s} = \\frac{%s}{%s}$' % (a, c, a, d, b, c)
        th_da_1_s = 'Nếu viết tỉ lệ thức có tử số vế trái là $%s$ và mẫu số vế phải là $%s$ thì ta được $\\frac{%s}{%s} = \\frac{%s}{%s}$' % (a, c, a, b, d, c)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Khi $%s$ là ngoại tỉ thứ nhất và $%s$ là ngoại tỉ thứ hai thì hai số còn lại là $%s$ và $%s$ phải nằm ở vị trí hai trung tỉ. Do đó tỉ lệ thức đúng là $\\frac{%s}{%s} = \\frac{%s}{%s}$.'''
            % (a, c, d, b, a, d, b, c)
        )

        vd_da_1_d = '\\True Tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{%s}$ có giá trị mỗi tỉ số bằng $%s$' % (b, d, c, a, m)
        vd_da_1_s = 'Tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{%s}$ có giá trị mỗi tỉ số bằng $-%s$' % (b, d, c, a, m)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Ta có $\\frac{%s}{%s} = %s$ và $\\frac{%s}{%s} = %s$. Vậy tỉ lệ thức $\\frac{%s}{%s} = \\frac{%s}{%s}$ có giá trị mỗi tỉ số bằng $%s$.'''
            % (b, d, m, c, a, m, b, d, c, a, m)
        )

        vdc_da_1_d = '\\True Có đúng $4$ tỉ lệ thức khác nhau được lập từ bốn số $%s; %s; %s; %s$' % (a, b, c, d)
        vdc_da_1_s = 'Chỉ lập được duy nhất $2$ tỉ lệ thức từ bốn số $%s; %s; %s; %s$ vì có chứa số âm' % (a, b, c, d)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Vì cả bốn số $%s; %s; %s; %s$ đều khác $0$ và thỏa mãn $(%s) \\cdot %s = (%s) \\cdot %s$ nên theo tính chất của tỉ lệ thức, ta lập được đúng $4$ tỉ lệ thức là $\\frac{%s}{%s} = \\frac{%s}{%s}$; $\\frac{%s}{%s} = \\frac{%s}{%s}$; $\\frac{%s}{%s} = \\frac{%s}{%s}$; $\\frac{%s}{%s} = \\frac{%s}{%s}$.'''
            % (a, b, c, d, a, b, c, d, a, c, d, b, a, d, b, c, b, c, d, a, b, d, c, a)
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
