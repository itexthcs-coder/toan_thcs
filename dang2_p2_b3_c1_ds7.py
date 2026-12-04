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


def bt_dang2_p2_b3_c1_ds7(self):
    # Dạng 2: Quy tắc nhân và chia hai luỹ thừa cùng cơ số
    q = random.choice([2, 3, 5])
    m = random.randint(2, 4)
    n = random.randint(3, 5)
    k = random.randint(2, m + n - 2)
    hieu = m + n - k
    val_A = Fraction(-1, q) ** hieu
    sign_str = '-' if val_A < 0 else ''

    noidungcauhoi = ('''Cho biểu thức $A = \\left(-\\dfrac{1}{%s}\\right)^%s \\cdot \\left(-\\dfrac{1}{%s}\\right)^%s : \\left(-\\dfrac{1}{%s}\\right)^%s$. Xét tính đúng sai của các khẳng định sau:'''
                     % (q, m, q, n, q, k))

    # Mệnh đề a
    nb_da_1_d = '\\True Tích $\\left(-\\dfrac{1}{%s}\\right)^%s \\cdot \\left(-\\dfrac{1}{%s}\\right)^%s$ viết gọn dưới dạng luỹ thừa là $\\left(-\\dfrac{1}{%s}\\right)^{%s}$' % (q, m, q, n, q, m + n)
    nb_da_1_s = 'Tích $\\left(-\\dfrac{1}{%s}\\right)^%s \\cdot \\left(-\\dfrac{1}{%s}\\right)^%s$ viết gọn dưới dạng luỹ thừa là $\\left(-\\dfrac{1}{%s}\\right)^{%s}$' % (q, m, q, n, q, m * n)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Áp dụng quy tắc nhân hai luỹ thừa cùng cơ số, ta giữ nguyên cơ số và cộng hai số mũ: $\\left(-\\dfrac{1}{%s}\\right)^%s \\cdot \\left(-\\dfrac{1}{%s}\\right)^%s = \\left(-\\dfrac{1}{%s}\\right)^{%s + %s} = \\left(-\\dfrac{1}{%s}\\right)^{%s}$.'''
                    % (q, m, q, n, q, m, n, q, m + n))
    list_nb_2 = [loigiai_nb_1]

    # Mệnh đề b
    th_da_1_d = '\\True Kết quả rút gọn của biểu thức $A$ là $\\left(-\\dfrac{1}{%s}\\right)^{%s}$' % (q, hieu)
    th_da_1_s = 'Kết quả rút gọn của biểu thức $A$ là $\\left(-\\dfrac{1}{%s}\\right)^{%s}$' % (q, m + n + k)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Ta có $A = \\left(-\\dfrac{1}{%s}\\right)^{%s} : \\left(-\\dfrac{1}{%s}\\right)^%s = \\left(-\\dfrac{1}{%s}\\right)^{%s - %s} = \\left(-\\dfrac{1}{%s}\\right)^{%s}$.'''
                    % (q, m + n, q, k, q, m + n, k, q, hieu))
    list_th_2 = [loigiai_th_1]

    # Mệnh đề c
    vd_da_1_d = '\\True Giá trị của $A$ bằng $%s\\dfrac{1}{%s}$' % (sign_str, abs(val_A.denominator))
    vd_da_1_s = 'Giá trị của $A$ bằng $%s\\dfrac{1}{%s}$' % ('-' if sign_str == '' else '', abs(val_A.denominator))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Ta tính được $A = \\left(-\\dfrac{1}{%s}\\right)^{%s} = %s\\dfrac{1}{%s}$.'''
                    % (q, hieu, sign_str, abs(val_A.denominator)))
    list_vd_2 = [loigiai_vd_1]

    # Mệnh đề d
    vdc_da_1_d = '\\True Nếu nhân thêm $A$ với $\\left(-\\dfrac{1}{%s}\\right)^0$ thì giá trị của $A$ không thay đổi' % q
    vdc_da_1_s = 'Nếu nhân thêm $A$ với $\\left(-\\dfrac{1}{%s}\\right)^0$ thì giá trị của $A$ bằng $0$' % q
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Vì $\\left(-\\dfrac{1}{%s}\\right)^0 = 1$ nên $A \\cdot \\left(-\\dfrac{1}{%s}\\right)^0 = A \\cdot 1 = A$, giá trị của $A$ không thay đổi.'''
                     % (q, q))
    list_vdc_2 = [loigiai_vdc_1]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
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

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\choiceTFn \n' +
               '{' + str(shuffled_answers_nb[0]) + '}\n' +
               '{' + str(shuffled_answers_th[0]) + '}\n' +
               '{' + str(shuffled_answers_vd[0]) + '}\n' +
               '{' + str(shuffled_answers_vdc[0]) + '}\n' +
               '\\loigiai{ \n' +
               '\\begin{enumEX}[a)]{1} \n' +
               '\\item ' + str(shuffled_solutions_nb[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\\\\*\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
