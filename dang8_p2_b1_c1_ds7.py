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

def fmt_vn(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        if val.numerator < 0:
            return "-\\dfrac{%d}{%d}" % (abs(val.numerator), val.denominator)
        return "\\dfrac{%d}{%d}" % (val.numerator, val.denominator)
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', ',')
    return s

def fmt_dec(val_dec):
    s = format(val_dec, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
        s = s.replace('.', ',')
    return s

def bt_dang8_p2_b1_c1_ds7(self):
    # Dạng 8: Vị trí tương đối của các điểm biểu diễn số hữu tỉ trên trục số
    a_dec = random.choice([Decimal('-0.4'), Decimal('-0.3'), Decimal('-0.25')])
    b_tu = random.choice([3, 4])
    b_mau = 5
    b_frac = Fraction(-b_tu, b_mau)
    b_dec = Decimal(-b_tu) / Decimal(b_mau)
    c_frac = random.choice([Fraction(1, 2), Fraction(3, 5), Fraction(3, 4)])
    c_dec = Decimal(c_frac.numerator) / Decimal(c_frac.denominator)

    noidungcauhoi = (
        '''Trên trục số nằm ngang gốc $O$, gọi $A, B, C$ lần lượt là các điểm biểu diễn các số hữu tỉ $%s$; $%s$ và $%s$.'''
        % (fmt_dec(a_dec), fmt_vn(b_frac), fmt_vn(c_frac))
    )

    nb_da_1_d = '\\True Điểm $A$ nằm trước gốc $O$ và điểm $C$ nằm sau gốc $O$'
    nb_da_1_s = 'Cả hai điểm $A$ và $C$ đều nằm trước gốc $O$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        '''Vì $%s < 0$ nên điểm $A$ nằm trước (bên trái) gốc $O$; vì $%s > 0$ nên điểm $C$ nằm sau (bên phải) gốc $O$.'''
        % (fmt_dec(a_dec), fmt_vn(c_frac))
    )
    list_nb_2 = [loigiai_nb_1]

    th_da_1_d = '\\True Điểm $B$ nằm bên trái điểm $A$ trên trục số'
    th_da_1_s = 'Điểm $B$ nằm bên phải điểm $A$ trên trục số'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        '''Ta có $%s = %s$. Vì $%s < %s$ nên điểm $B$ nằm trước (bên trái) điểm $A$ trên trục số.'''
        % (fmt_vn(b_frac), fmt_dec(b_dec), fmt_dec(b_dec), fmt_dec(a_dec))
    )
    list_th_2 = [loigiai_th_1]

    vd_da_1_d = '\\True Điểm $A$ nằm giữa hai điểm $B$ và $C$ trên trục số'
    vd_da_1_s = 'Điểm $B$ nằm giữa hai điểm $A$ và $C$ trên trục số'
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        '''Ta có $%s < %s < %s$ (do $%s < %s < %s$) nên theo thứ tự từ trái sang phải là điểm $B$, điểm $A$, điểm $C$. Vậy điểm $A$ nằm giữa $B$ và $C$.'''
        % (fmt_vn(b_frac), fmt_dec(a_dec), fmt_vn(c_frac), fmt_dec(b_dec), fmt_dec(a_dec), fmt_dec(c_dec))
    )
    list_vd_2 = [loigiai_vd_1]

    vdc_da_1_d = '\\True Khoảng cách từ điểm $B$ đến gốc $O$ bằng $%s$ đơn vị' % fmt_dec(abs(b_dec))
    vdc_da_1_s = 'Khoảng cách từ điểm $B$ đến gốc $O$ nhỏ hơn khoảng cách từ điểm $A$ đến gốc $O$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        '''Điểm $B$ biểu diễn số $%s$ nên khoảng cách từ $B$ đến gốc $O$ là $%s$ đơn vị (lớn hơn khoảng cách từ $A$ đến $O$ là $%s$ đơn vị).'''
        % (fmt_dec(b_dec), fmt_dec(abs(b_dec)), fmt_dec(abs(a_dec)))
    )
    list_vdc_2 = [loigiai_vdc_1]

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

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth}\n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn\n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{\n' +
               '\\begin{enumEX}[a)]{1}\n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}}\n' +
               '\\end{ex}\n' +
               '\\end{minipage}\n\n')
    return content
