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

def fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

def fmt_num(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        d = Decimal(str(val)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP).normalize()
        s = format(d, 'f')
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    d = Decimal(str(val)).normalize()
    s = format(d, 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')
def bt_dang2_p2_b4_c9_hh8(self):
    # Dạng 2: Hai tam giác vuông đồng dạng theo trường hợp hai cạnh góc vuông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = random.choice([2, 3, 4])
        b = random.choice([3, 5, 7])
        m1 = random.choice([2, 3])
        m2 = random.choice([4, 5])
        MN = a * m1
        MP = b * m1
        DE = a * m2
        DF = b * m2
        k_frac = Fraction(m1, m2)
        k_sq = Fraction(m1**2, m2**2)
        k_str = fmt_frac(k_frac)
        k_sq_str = fmt_frac(k_sq)
        rad = a**2 + b**2
        NP_str = '%s\\sqrt{%s}' % (m1, rad)
        EF_str = '%s\\sqrt{%s}' % (m2, rad)
        EF_sai_str = '%s\\sqrt{%s}' % (m2 + 1, rad)

        tabular_info = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            'Tam giác vuông & Cạnh góc vuông 1 & Cạnh góc vuông 2 \\\\ \n'
            '\\hline\n'
            '$\\triangle MNP$ (vuông tại $M$) & $MN = %s\\text{ cm}$ & $MP = %s\\text{ cm}$ \\\\ \n'
            '\\hline\n'
            '$\\triangle DEF$ (vuông tại $D$) & $DE = %s\\text{ cm}$ & $DF = %s\\text{ cm}$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (MN, MP, DE, DF)
        )

        noidungcauhoi = (
            '''Cho hai tam giác vuông $\\triangle MNP$ (vuông tại $M$) và $\\triangle DEF$ (vuông tại $D$) có kích thước các cạnh góc vuông được cho trong bảng sau:\\n%s'''
            % tabular_info
        )

        nb_da_1_d = '\\True $\\triangle MNP \\backsim \\triangle DEF$ theo trường hợp hai cạnh góc vuông'
        nb_da_1_s = '$\\triangle MNP \\backsim \\triangle DFE$ theo trường hợp hai cạnh góc vuông'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True $\\widehat{N} = \\widehat{E}$ và $\\widehat{P} = \\widehat{F}$'
        th_da_1_s = '$\\widehat{N} = \\widehat{F}$ và $\\widehat{P} = \\widehat{E}$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Tỉ số chu vi của $\\triangle MNP$ và $\\triangle DEF$ bằng $%s$' % k_str
        vd_da_1_s = 'Tỉ số chu vi của $\\triangle MNP$ và $\\triangle DEF$ bằng $%s$' % k_sq_str
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Biết $NP = %s\\text{ cm}$, độ dài cạnh huyền $EF$ bằng $%s\\text{ cm}$' % (NP_str, EF_str)
        vdc_da_1_s = 'Biết $NP = %s\\text{ cm}$, độ dài cạnh huyền $EF$ bằng $%s\\text{ cm}$' % (NP_str, EF_sai_str)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Xét hai tam giác vuông $\\triangle MNP$ (vuông tại $M$) và $\\triangle DEF$ (vuông tại $D$), ta có: \\ $\\frac{MN}{DE} = \\frac{%s}{%s} = %s$ và $\\frac{MP}{DF} = \\frac{%s}{%s} = %s$. \\ Suy ra $\\frac{MN}{DE} = \\frac{MP}{DF} = %s$, do đó $\\triangle MNP \\backsim \\triangle DEF$ (hai cạnh góc vuông tỉ lệ).'''
            % (MN, DE, k_str, MP, DF, k_str, k_str)
        )
        loigiai_th_1 = (
            '''Vì $\\triangle MNP \\backsim \\triangle DEF$ nên các góc tương ứng bằng nhau: $\\widehat{N} = \\widehat{E}$ và $\\widehat{P} = \\widehat{F}$.'''
        )
        loigiai_vd_1 = (
            '''Tỉ số chu vi của hai tam giác đồng dạng bằng tỉ số đồng dạng nên $\\frac{C_{MNP}}{C_{DEF}} = k = %s$.'''
            % k_str
        )
        loigiai_vdc_1 = (
            '''Vì $\\triangle MNP \\backsim \\triangle DEF$ theo tỉ số $k = %s$ nên $\\frac{NP}{EF} = %s$. \\ Suy ra $EF = NP : %s = %s \\cdot \\frac{%s}{%s} = %s\\text{ cm}$.'''
            % (k_str, k_str, k_str, NP_str, m2, m1, EF_str)
        )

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

        content = (
            '\\begin{minipage}{\\textwidth} \n'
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
            '\\end{ex}\n \\end{minipage}\n\n'
        )
        return content
