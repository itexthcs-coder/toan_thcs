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


def bt_dang4_p4_b1_c1_ds7(self):
    # Dạng 4: Sắp xếp thành tích thi đấu thể thao (số nhỏ hơn xếp hạng cao hơn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        shift = random.choice([0, 1])
        base = 10 + shift
        tA = Decimal(str(base)) + Decimal('0.18')
        tB = Decimal(str(base)) + Decimal('0.16')
        tuC = 5 * base + 1
        tC = Decimal(str(base)) + Decimal('0.2')
        tD = Decimal(str(base)) + Decimal('0.155')

        str_tA = fmt_vn(tA, 2)
        str_tB_hs = '%s\\dfrac{4}{25}' % base
        str_tB_tp = fmt_vn(tB, 2)
        str_tC_ps = '\\dfrac{%s}{5}' % tuC
        str_tC_tp = fmt_vn(tC, 1)
        str_tD = fmt_vn(tD, 3)

        noidungcauhoi = (
            'Trong vòng loại chạy cự li $100\\text{ m}$ nam, thành tích của bốn vận động viên A, B, C, D được thống kê như sau (biết người có thời gian chạy ít hơn thì xếp hạng cao hơn):\\\\'
            '\\begin{center}'
            '\\begin{tabular}{|c|c|c|c|c|}'
            '\\hline '
            'Vận động viên & A & B & C & D \\\\ '
            '\\hline '
            'Thời gian (giây) & $%s$ & $%s$ & $%s$ & $%s$ \\\\ '
            '\\hline '
            '\\end{tabular}'
            '\\end{center}'
            'Xét tính đúng sai của các khẳng định sau:'
            % (str_tA, str_tB_hs, str_tC_ps, str_tD)
        )

        nb_da_1_d = '\\True Thành tích của vận động viên B viết dưới dạng số thập phân là $%s$ giây' % str_tB_tp
        nb_da_1_s = 'Thành tích của vận động viên B viết dưới dạng số thập phân là $%s$ giây' % fmt_vn(Decimal(str(base)) + Decimal('0.4'), 1)
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
        loigiai_nb_1 = 'Ta có $%s = %s + \\dfrac{4}{25} = %s + 0,16 = %s$ (giây).' % (str_tB_hs, base, base, str_tB_tp)

        th_da_1_d = '\\True Vận động viên C về đích chậm hơn vận động viên A'
        th_da_1_s = 'Vận động viên C về đích nhanh hơn vận động viên A'
        list_th_da_1 = [th_da_1_d, th_da_1_s]
        loigiai_th_1 = 'Ta có $%s = %s$ giây. Vì $%s > %s$ nên vận động viên C mất nhiều thời gian hơn, tức về đích chậm hơn vận động viên A.' % (str_tC_ps, str_tC_tp, str_tC_tp, str_tA)

        vd_da_1_d = '\\True Vận động viên D giành hạng Nhất trong vòng loại'
        vd_da_1_s = 'Vận động viên B giành hạng Nhất trong vòng loại'
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
        loigiai_vd_1 = 'So sánh thời gian chạy: $%s < %s < %s < %s$. Vận động viên D có thời gian ít nhất nên giành hạng Nhất.' % (str_tD, str_tB_tp, str_tA, str_tC_tp)

        vdc_da_1_d = '\\True Thứ tự xếp hạng từ Nhất đến Tư lần lượt là: D, B, A, C'
        vdc_da_1_s = 'Thứ tự xếp hạng từ Nhất đến Tư lần lượt là: C, A, B, D'
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
        loigiai_vdc_1 = 'Vì $%s < %s < %s < %s$ nên thứ tự từ nhanh nhất đến chậm nhất (từ hạng Nhất đến hạng Tư) là: D, B, A, C.' % (str_tD, str_tB_tp, str_tA, str_tC_tp)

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
