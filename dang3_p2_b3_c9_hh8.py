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

def bt_dang3_p2_b3_c9_hh8(self):
    # Dạng 3: Áp dụng định lí Pythagore đảo kiểm tra tam giác vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ba = [(6, 8, 10), (8, 15, 17), (5, 12, 13), (9, 12, 15), (7, 24, 25), (10, 24, 26)]
        a, b, c = random.choice(bo_ba)
        tong_bp = a**2 + b**2
        c_tang = c + 1

        bang_so_lieu = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|}\n'
            '\\hline\n'
            'Cạnh & $AB$ & $AC$ & $BC$ \\\\ \\hline\n'
            'Độ dài ($\\text{cm}$) & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}' % (a, b, c)
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ có độ dài ba cạnh được cho trong bảng sau:%s'''
            % (bang_so_lieu)
        )

        # Ý a (nb)
        nb_da_1_d = '\\True Tổng bình phương độ dài hai cạnh $AB$ và $AC$ bằng $%s$' % tong_bp
        nb_da_1_s = 'Tổng bình phương độ dài hai cạnh $AB$ và $AC$ bằng $%s$' % (a + b)**2
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = '''Ta có $AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s$.''' % (a, b, a**2, b**2, tong_bp)

        # Ý b (th)
        th_da_1_d = '\\True Tam giác $ABC$ là tam giác vuông tại đỉnh $A$'
        th_da_1_s = 'Tam giác $ABC$ là tam giác vuông tại đỉnh $B$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = (
            '''Vì $AB^2 + AC^2 = %s$ và $BC^2 = %s^2 = %s$ nên $BC^2 = AB^2 + AC^2$.\\\\
Theo định lí Pythagore đảo, tam giác $ABC$ vuông tại đỉnh $A$ (đỉnh đối diện với cạnh lớn nhất $BC$).'''
            % (tong_bp, c, c**2)
        )

        # Ý c (vd)
        vd_da_1_d = '\\True Góc $A$ của tam giác $ABC$ là góc lớn nhất và có số đo bằng $90^\\circ$'
        vd_da_1_s = 'Góc $C$ của tam giác $ABC$ là góc lớn nhất và có số đo bằng $90^\\circ$'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = '''Vì tam giác $ABC$ vuông tại $A$ nên $\\widehat{A} = 90^\\circ$, hai góc $B$ và $C$ đều là góc nhọn nên góc $A$ là góc lớn nhất.'''

        # Ý d (vdc)
        vdc_da_1_d = '\\True Nếu giữ nguyên $AB, AC$ và tăng độ dài $BC$ lên $%s\\text{ cm}$ thì tam giác mới không phải tam giác vuông' % c_tang
        vdc_da_1_s = 'Nếu giữ nguyên $AB, AC$ và tăng độ dài $BC$ lên $%s\\text{ cm}$ thì tam giác mới vẫn là tam giác vuông' % c_tang
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = (
            '''Khi tăng $BC$ lên $%s\\text{ cm}$ (thỏa mãn bất đẳng thức tam giác vì $%s + %s > %s$), cạnh lớn nhất là $BC = %s\\text{ cm}$.\\\\
Ta có $BC^2 = %s^2 = %s \\neq %s = AB^2 + AC^2$, do đó tam giác mới không phải là tam giác vuông.'''
            % (c_tang, a, b, c_tang, c_tang, c_tang, c_tang**2, tong_bp)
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
