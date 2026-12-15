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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D



def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def is_square(n):
    if n < 0:
        return False
    r = int(n ** 0.5)
    return r * r == n

def fmt_set(vals):
    return '\\{' + '; '.join(str(v) for v in vals) + '\\}'

def classify_ev(bools):
    if all(bools):
        return 'chắc chắn'
    if not any(bools):
        return 'không thể'
    return 'ngẫu nhiên'

def bt_dang8_p2_b1_c8_ds7(self):
    # Dạng 8: Phân tích điều kiện của tham số nguyên m để biến cố là chắc chắn, không thể hoặc ngẫu nhiên
    a1 = random.choice([2, 3, 4])
    S = [a1, a1 + 3, a1 + 6, a1 + 9]
    mn, mx = S[0], S[-1]
    noidungcauhoi = ('Chọn ngẫu nhiên một số $x$ từ tập hợp $S = %s$. Xét biến cố $E$: "$x + m > 10$" (với $m$ là số nguyên). Kiểm tra tính đúng, sai của các khẳng định sau:' % fmt_set(S))

    # x + m > 10 <=> x > 10 - m
    # Chắc chắn <=> mọi x in S thỏa <=> mn + m > 10 <=> m >= 11 - mn
    m_cert = 11 - mn
    # Không thể <=> mọi x in S đều <= 10 - m <=> mx + m <= 10 <=> m <= 10 - mx
    m_imp = 10 - mx
    # Ngẫu nhiên <=> m_imp < m < m_cert
    m_rand = (m_imp + m_cert) // 2

    nb_da_1_d = '\\True Khi $m = %s$, biến cố $E$ là biến cố chắc chắn' % m_cert
    nb_da_1_s = 'Khi $m = %s$, biến cố $E$ là biến cố ngẫu nhiên' % m_cert
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Với $m = %s$, giá trị nhỏ nhất của $x + m$ là $%s + (%s) = 11 > 10$, nên $x + m > 10$ luôn đúng với mọi $x \\in S$. Biến cố $E$ chắc chắn.' % (m_cert, mn, m_cert))

    th_da_1_d = '\\True Khi $m = %s$, biến cố $E$ là biến cố không thể' % m_imp
    th_da_1_s = 'Khi $m = %s$, biến cố $E$ là biến cố chắc chắn' % m_imp
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Với $m = %s$, giá trị lớn nhất của $x + m$ là $%s + (%s) = 10$ (không lớn hơn $10$), nên không bao giờ có $x + m > 10$. Biến cố $E$ không thể.' % (m_imp, mx, m_imp))

    vd_da_1_d = '\\True Khi $m = %s$, biến cố $E$ là biến cố ngẫu nhiên' % m_rand
    vd_da_1_s = 'Khi $m = %s$, biến cố $E$ là biến cố không thể' % m_rand
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Với $m = %s$, ta có $%s + (%s) = %s \\le 10$ nhưng $%s + (%s) = %s > 10$, nên biến cố $E$ có thể xảy ra hoặc không xảy ra (ngẫu nhiên).' % (m_rand, mn, m_rand, mn + m_rand, mx, m_rand, mx + m_rand))

    vdc_da_1_d = '\\True Giá trị nguyên nhỏ nhất của $m$ để $E$ là biến cố chắc chắn là $m = %s$' % m_cert
    vdc_da_1_s = 'Giá trị nguyên nhỏ nhất của $m$ để $E$ là biến cố chắc chắn là $m = %s$' % (m_cert - 1)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Để $x + m > 10$ đúng với mọi $x \\in S$ thì cần $%s + m > 10 \\Leftrightarrow m > %s$. Vì $m \\in \\mathbb{Z}$ nên giá trị nhỏ nhất là $m = %s$.' % (mn, 10 - mn, m_cert))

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

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
