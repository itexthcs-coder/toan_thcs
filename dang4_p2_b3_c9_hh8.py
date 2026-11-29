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
    s = str(val)
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')

def round_vn(val, dec='0.1'):
    d = Decimal(str(val)).quantize(Decimal(dec), rounding=ROUND_HALF_UP)
    return fmt_vn(d)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang4_p2_b3_c9_hh8(self):
    # Dạng 4: Tìm điều kiện độ dài cạnh x để tam giác vuông tại các đỉnh chỉ định
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
        a, b, c = random.choice(bo_ba)
        x_sq_k = b**2 - a**2
        x_k_approx = round_vn(math.sqrt(x_sq_k), '0.1')
        x_k_sai = round_vn(math.sqrt(x_sq_k) + 1.5, '0.1')

        noidungcauhoi = (
            '''Cho tam giác $HKI$ có $HK = %s\\text{ cm}$, $HI = %s\\text{ cm}$ và $KI = x\\text{ (cm)}$ (với $x > 0$).'''
            % (a, b)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Nếu tam giác $HKI$ vuông tại $H$ thì $x = %s\\text{ cm}$' % c
        nb_da_1_s = 'Nếu tam giác $HKI$ vuông tại $H$ thì $x = %s\\text{ cm}$' % (a + b)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = (
            '''Nếu tam giác $HKI$ vuông tại $H$ thì cạnh huyền là $KI = x$.\\\\
Theo định lí Pythagore, ta có $x^2 = HK^2 + HI^2 = %s^2 + %s^2 = %s \\Rightarrow x = %s\\text{ (cm)}$.'''
            % (a, b, c**2, c)
        )

        # Ý b (th)
        th_da_1_d = '\\True Nếu tam giác $HKI$ vuông tại $K$ thì $x^2 = %s^2 - %s^2$' % (b, a)
        th_da_1_s = 'Nếu tam giác $HKI$ vuông tại $K$ thì $x^2 = %s^2 + %s^2$' % (b, a)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Nếu tam giác $HKI$ vuông tại $K$ thì cạnh huyền là $HI = %s\\text{ cm}$.\\\\
Theo định lí Pythagore, ta có $HK^2 + KI^2 = HI^2 \\Rightarrow x^2 = %s^2 - %s^2$.'''
            % (b, b, a)
        )

        # Ý c (vd)
        vd_da_1_d = '\\True Khi tam giác $HKI$ vuông tại $K$, độ dài $x$ làm tròn đến chữ số thập phân thứ nhất là $%s\\text{ cm}$' % x_k_approx
        vd_da_1_s = 'Khi tam giác $HKI$ vuông tại $K$, độ dài $x$ làm tròn đến chữ số thập phân thứ nhất là $%s\\text{ cm}$' % x_k_sai
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = (
            '''Khi tam giác $HKI$ vuông tại $K$, ta có $x^2 = %s^2 - %s^2 = %s - %s = %s$.\\\\
Suy ra $x = \\sqrt{%s} \\approx %s\\text{ (cm)}$.'''
            % (b, a, b**2, a**2, x_sq_k, x_sq_k, x_k_approx)
        )

        # Ý d (vdc)
        vdc_da_1_d = '\\True Không tồn tại giá trị nào của $x$ để tam giác $HKI$ vuông tại $I$'
        vdc_da_1_s = 'Nếu tam giác $HKI$ vuông tại $I$ thì $x = %s\\text{ cm}$' % c
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Nếu tam giác $HKI$ vuông tại $I$ thì $HK$ là cạnh huyền nên $HK > HI$.\\\\
Tuy nhiên $HK = %s\\text{ cm} < HI = %s\\text{ cm}$ (vô lí). Vậy không tồn tại giá trị nào của $x$ để tam giác $HKI$ vuông tại $I$.'''
            % (a, b)
        )

        while True:
            nb_da_1 = random.choice(list_nb_da_1)
            th_da_1 = random.choice(list_th_da_1)
            vd_da_1 = random.choice(list_vd_da_1)
            vdc_da_1 = random.choice(list_vdc_da_1)
            answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
            if 1 <= count_true_answers(answers) <= 3:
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
