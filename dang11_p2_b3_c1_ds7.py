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


def bt_dang11_p2_b3_c1_ds7(self):
    # Dạng 11: Bài toán tìm cơ số có hai trường hợp số mũ chẵn
    p, q = random.choice([(3, 4), (2, 5), (3, 5)])
    vp_tu = p ** 2
    vp_mau = q ** 2
    x1 = Fraction(p - 1, q)
    x2 = Fraction(-p - 1, q)
    tong_x = x1 + x2
    sign_x1 = '-' if x1 < 0 else ''
    sign_x2 = '-' if x2 < 0 else ''
    sign_tong = '-' if tong_x < 0 else ''

    noidungcauhoi = ('''Xét bài toán tìm số hữu tỉ $x$ biết $\\left(x + \\dfrac{1}{%s}\\right)^2 = \\dfrac{%s}{%s}$.'''
                     % (q, vp_tu, vp_mau))

    # Mệnh đề a
    nb_da_1_d = '\\True Có hai số hữu tỉ có bình phương bằng $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$ và $-\\dfrac{%s}{%s}$' % (vp_tu, vp_mau, p, q, p, q)
    nb_da_1_s = 'Có duy nhất một số hữu tỉ có bình phương bằng $\\dfrac{%s}{%s}$ là $\\dfrac{%s}{%s}$' % (vp_tu, vp_mau, p, q)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Vì $\\left(\\dfrac{%s}{%s}\\right)^2 = \\dfrac{%s}{%s}$ và $\\left(-\\dfrac{%s}{%s}\\right)^2 = \\dfrac{%s}{%s}$ nên có hai số hữu tỉ thoả mãn.'''
                    % (p, q, vp_tu, vp_mau, p, q, vp_tu, vp_mau))
    list_nb_2 = [loigiai_nb_1]

    # Mệnh đề b
    th_da_1_d = '\\True Bài toán dẫn đến hai trường hợp: $x + \\dfrac{1}{%s} = \\dfrac{%s}{%s}$ hoặc $x + \\dfrac{1}{%s} = -\\dfrac{%s}{%s}$' % (q, p, q, q, p, q)
    th_da_1_s = 'Bài toán chỉ có một trường hợp duy nhất: $x + \\dfrac{1}{%s} = \\dfrac{%s}{%s}$' % (q, p, q)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Từ $\\left(x + \\dfrac{1}{%s}\\right)^2 = \\left(\\dfrac{%s}{%s}\\right)^2 = \\left(-\\dfrac{%s}{%s}\\right)^2$, ta chia thành hai trường hợp: $x + \\dfrac{1}{%s} = \\dfrac{%s}{%s}$ hoặc $x + \\dfrac{1}{%s} = -\\dfrac{%s}{%s}$.'''
                    % (q, p, q, p, q, q, p, q, q, p, q))
    list_th_2 = [loigiai_th_1]

    # Mệnh đề c
    str_x1 = ('%s\\dfrac{%s}{%s}' % (sign_x1, abs(x1.numerator), x1.denominator)) if x1.denominator != 1 else str(x1.numerator)
    str_x2 = ('%s\\dfrac{%s}{%s}' % (sign_x2, abs(x2.numerator), x2.denominator)) if x2.denominator != 1 else str(x2.numerator)
    vd_da_1_d = '\\True Hai giá trị của $x$ tìm được lần lượt là $%s$ và $%s$' % (str_x1, str_x2)
    vd_da_1_s = 'Hai giá trị của $x$ tìm được lần lượt là $\\dfrac{%s}{%s}$ và $-\\dfrac{%s}{%s}$' % (p, q, p, q)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Trường hợp 1: $x + \\dfrac{1}{%s} = \\dfrac{%s}{%s} \\Rightarrow x = %s$.\\ Trường hợp 2: $x + \\dfrac{1}{%s} = -\\dfrac{%s}{%s} \\Rightarrow x = %s$.'''
                    % (q, p, q, str_x1, q, p, q, str_x2))
    list_vd_2 = [loigiai_vd_1]

    # Mệnh đề d
    str_tong = ('%s\\dfrac{%s}{%s}' % (sign_tong, abs(tong_x.numerator), tong_x.denominator)) if tong_x.denominator != 1 else str(tong_x.numerator)
    vdc_da_1_d = '\\True Tổng các giá trị của $x$ thoả mãn đề bài bằng $%s$' % str_tong
    vdc_da_1_s = 'Tổng các giá trị của $x$ thoả mãn đề bài bằng $0$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Tổng hai giá trị tìm được là $%s + \\left(%s\\right) = %s$.'''
                     % (str_x1, str_x2, str_tong))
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
               '\\item ' + str(shuffled_solutions_nb[0]) + '\\\\\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\\\\\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\\\\\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
