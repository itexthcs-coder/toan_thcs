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

def fmt_vn(val, dec=2):
    d = Decimal(str(val)).quantize(Decimal('1.' + '0'*dec) if dec > 0 else Decimal('1'), rounding=ROUND_HALF_UP)
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def bt_dang18_p4_b1_c1_ds7(self):
    # Dạng 18: Vận dụng tính chất phân số bằng nhau để tìm nhiều số hữu tỉ nằm giữa hai số cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        mau = random.choice([7, 9, 11, 12])
        tu_lon = random.choice([4, 5])
        tu_nho = tu_lon + 1

        noidungcauhoi = (
            'Cho hai số hữu tỉ $a = -\\dfrac{%s}{%s}$ và $b = -\\dfrac{%s}{%s}$. Xét tính đúng sai của các khẳng định sau:'
            % (tu_nho, mau, tu_lon, mau)
        )

        nb_da_1_d = '\\True Trên trục số, điểm biểu diễn số $a$ nằm bên trái điểm biểu diễn số $b$'
        nb_da_1_s = 'Trên trục số, điểm biểu diễn số $a$ nằm bên phải điểm biểu diễn số $b$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Vì $-%s < -%s$ và $%s > 0$ nên $-\\dfrac{%s}{%s} < -\\dfrac{%s}{%s}$, tức là $a < b$. Do đó điểm $a$ nằm bên trái điểm $b$.' % (tu_nho, tu_lon, mau, tu_nho, mau, tu_lon, mau)

        th_da_1_d = '\\True Viết dưới dạng phân số có mẫu bằng $%s$ thì $a = -\\dfrac{%s}{%s}$ và $b = -\\dfrac{%s}{%s}$' % (5 * mau, 5 * tu_nho, 5 * mau, 5 * tu_lon, 5 * mau)
        th_da_1_s = 'Không thể viết $a$ và $b$ dưới dạng hai phân số có cùng mẫu là $%s$' % (5 * mau)
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Nhân cả tử và mẫu của mỗi phân số với $5$, ta được $a = -\\dfrac{%s}{%s}$ và $b = -\\dfrac{%s}{%s}$.' % (5 * tu_nho, 5 * mau, 5 * tu_lon, 5 * mau)

        vd_da_1_d = '\\True Có ít nhất bốn số hữu tỉ khác nhau nằm giữa $a$ và $b$'
        vd_da_1_s = 'Không có số hữu tỉ nào nằm giữa $a$ và $b$ vì $-%s$ và $-%s$ là hai số nguyên liên tiếp' % (tu_nho, tu_lon)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'Từ $-\\dfrac{%s}{%s} < -\\dfrac{%s}{%s}$, ta tìm được bốn số hữu tỉ nằm giữa $a$ và $b$ là: $-\\dfrac{%s}{%s}$; $-\\dfrac{%s}{%s}$; $-\\dfrac{%s}{%s}$; $-\\dfrac{%s}{%s}$.' % (5 * tu_nho, 5 * mau, 5 * tu_lon, 5 * mau, 5 * tu_nho - 1, 5 * mau, 5 * tu_nho - 2, 5 * mau, 5 * tu_nho - 3, 5 * mau, 5 * tu_nho - 4, 5 * mau)

        vdc_da_1_d = '\\True Giữa hai số hữu tỉ phân biệt bất kì luôn tồn tại vô số số hữu tỉ'
        vdc_da_1_s = 'Giữa hai số hữu tỉ phân biệt bất kì chỉ tồn tại hữu hạn số hữu tỉ'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Bằng cách nhân tử và mẫu của hai phân số cùng mẫu với một số nguyên dương $k$ lớn tùy ý, ta luôn tìm được $k - 1$ số hữu tỉ nằm giữa chúng. Vậy có vô số số hữu tỉ nằm giữa $a$ và $b$.'

        def count_true_answers(answers):
            return sum('\\True' in ans for ans in answers)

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
