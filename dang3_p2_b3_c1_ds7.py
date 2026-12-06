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


def bt_dang3_p2_b3_c1_ds7(self):
    # Dạng 3: Luỹ thừa của luỹ thừa và đổi cơ số
    q = random.choice([2, 3, 5])
    m = random.choice([2, 4])
    n = random.choice([2, 3])
    tich_mn = m * n
    tong_mn = m + n
    q2 = q ** 2
    n_half = tich_mn // 2

    noidungcauhoi = ('''Cho các số $M = \\left[\\left(-\\dfrac{1}{%s}\\right)^%s\\right]^%s$ và $N = \\left(\\dfrac{1}{%s}\\right)^{%s}$. Xét tính đúng sai của các khẳng định sau:'''
                     % (q, m, n, q2, n_half))

    # Mệnh đề a
    nb_da_1_d = '\\True $M = \\left(-\\dfrac{1}{%s}\\right)^{%s}$' % (q, tich_mn)
    nb_da_1_s = '$M = \\left(-\\dfrac{1}{%s}\\right)^{%s}$' % (q, tong_mn)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('''Áp dụng công thức luỹ thừa của luỹ thừa $(x^m)^n = x^{m \\cdot n}$, ta có $M = \\left[\\left(-\\dfrac{1}{%s}\\right)^%s\\right]^%s = \\left(-\\dfrac{1}{%s}\\right)^{%s \\cdot %s} = \\left(-\\dfrac{1}{%s}\\right)^{%s}$.'''
                    % (q, m, n, q, m, n, q, tich_mn))
    list_nb_2 = [loigiai_nb_1]

    # Mệnh đề b
    th_da_1_d = '\\True $M$ là một số hữu tỉ dương vì có số mũ tổng cộng là số chẵn'
    th_da_1_s = '$M$ là một số hữu tỉ âm vì cơ số là số âm'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('''Vì số mũ $%s$ là số chẵn nên $M = \\left(-\\dfrac{1}{%s}\\right)^{%s} = \\left(\\dfrac{1}{%s}\\right)^{%s} > 0$, tức là $M$ là số hữu tỉ dương.'''
                    % (tich_mn, q, tich_mn, q, tich_mn))
    list_th_2 = [loigiai_th_1]

    # Mệnh đề c
    vd_da_1_d = '\\True Viết $N$ dưới dạng luỹ thừa cơ số $\\dfrac{1}{%s}$ ta được $\\left(\\dfrac{1}{%s}\\right)^{%s}$' % (q, q, tich_mn)
    vd_da_1_s = 'Viết $N$ dưới dạng luỹ thừa cơ số $\\dfrac{1}{%s}$ ta được $\\left(\\dfrac{1}{%s}\\right)^{%s}$' % (q, q, n_half + 2)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('''Vì $\\dfrac{1}{%s} = \\left(\\dfrac{1}{%s}\\right)^2$ nên $N = \\left(\\dfrac{1}{%s}\\right)^{%s} = \\left[\\left(\\dfrac{1}{%s}\\right)^2\\right]^{%s} = \\left(\\dfrac{1}{%s}\\right)^{2 \\cdot %s} = \\left(\\dfrac{1}{%s}\\right)^{%s}$.'''
                    % (q2, q, q2, n_half, q, n_half, q, n_half, q, tich_mn))
    list_vd_2 = [loigiai_vd_1]

    # Mệnh đề d
    vdc_da_1_d = '\\True $M = N$'
    vdc_da_1_s = '$M < N$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('''Ta có $M = \\left(-\\dfrac{1}{%s}\\right)^{%s} = \\left(\\dfrac{1}{%s}\\right)^{%s}$ và $N = \\left(\\dfrac{1}{%s}\\right)^{%s}$, do đó $M = N$.'''
                     % (q, tich_mn, q, tich_mn, q, tich_mn))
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
               '\\item ' + str(shuffled_solutions_nb[0]) + '\\\\ \n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\\\\ \n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\\\\ \n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
