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

def bt_dang11_p2_b1_c8_ds7(self):
    # Dạng 11: Phân loại biến cố khi chọn ngẫu nhiên đồng thời hai số khác nhau từ một tập hợp số
    S = [1, 3, 5, 7, 9]
    pairs = [(S[i], S[j]) for i in range(len(S)) for j in range(i + 1, len(S))]
    noidungcauhoi = ('Chọn ngẫu nhiên đồng thời hai số phân biệt $a, b$ từ tập hợp các số lẻ $S = %s$. Xét các khẳng định sau:' % fmt_set(S))

    # a) a + b là số chẵn -> chắc chắn (lẻ + lẻ = chẵn)
    nb_da_1_d = '\\True Biến cố "Tổng $a + b$ là số chẵn" là biến cố chắc chắn'
    nb_da_1_s = 'Biến cố "Tổng $a + b$ là số chẵn" là biến cố ngẫu nhiên'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Mọi số trong $S$ đều là số lẻ; tổng của hai số lẻ bất kỳ luôn là số chẵn. Vậy đây là biến cố chắc chắn.')

    # b) a * b là số chẵn -> không thể (lẻ * lẻ = lẻ)
    th_da_1_d = '\\True Biến cố "Tích $a \\cdot b$ là số chẵn" là biến cố không thể'
    th_da_1_s = 'Biến cố "Tích $a \\cdot b$ là số chẵn" là biến cố ngẫu nhiên'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Tích của hai số lẻ luôn là số lẻ nên $a \\cdot b$ không bao giờ là số chẵn. Vậy đây là biến cố không thể.')

    # c) |a - b| >= 2 -> chắc chắn (hai số lẻ phân biệt cách nhau ít nhất 2)
    vd_da_1_d = '\\True Biến cố "Hiệu $|a - b| \\ge 2$" là biến cố chắc chắn'
    vd_da_1_s = 'Biến cố "Hiệu $|a - b| \\ge 2$" là biến cố ngẫu nhiên'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Hai số lẻ phân biệt trong $S = %s$ cách nhau ít nhất $2$ đơn vị nên $|a - b| \\ge 2$ luôn đúng.' % fmt_set(S))

    # d) a + b chia hết cho 4 -> ngẫu nhiên (vd 1+3=4 xảy ra, 1+5=6 không)
    k_div4 = random.choice([4, 6])
    vdc_da_1_d = '\\True Biến cố "Tổng $a + b$ chia hết cho $%s$" là biến cố ngẫu nhiên' % k_div4
    vdc_da_1_s = 'Biến cố "Tổng $a + b$ chia hết cho $%s$" là biến cố chắc chắn' % k_div4
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    yes_p = [p for p in pairs if (p[0] + p[1]) % k_div4 == 0][0]
    no_p = [p for p in pairs if (p[0] + p[1]) % k_div4 != 0][0]
    loigiai_vdc_1 = ('Cặp $(%s; %s)$ có tổng $%s$ chia hết cho $%s$, nhưng cặp $(%s; %s)$ có tổng $%s$ không chia hết cho $%s$. Vậy biến cố này ngẫu nhiên.' % (yes_p[0], yes_p[1], sum(yes_p), k_div4, no_p[0], no_p[1], sum(no_p), k_div4))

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
