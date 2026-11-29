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
def bt_dang12_p2_b4_c9_hh8(self):
    # Dạng 12: Tỉ số đường cao tương ứng và tỉ số diện tích của hai tam giác đồng dạng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pair = random.choice([(3, 5, 6, 10, 32, 18), (2, 3, 4, 6, 20, 16), (3, 4, 9, 12, 28, 36)])
        p, q, AH, DK, hieu_S, S_ABC = pair
        k_str = '\\frac{%s}{%s}' % (p, q)
        k_inv_str = '\\frac{%s}{%s}' % (q, p)
        k_sq_str = '\\frac{%s}{%s}' % (p**2, q**2)

        tabular_info = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            'Đại lượng & $\\triangle ABC$ & $\\triangle DEF$ \\\\ \n'
            '\\hline\n'
            'Đường cao tương ứng & $AH = %s\\text{ cm}$ & $DK$ \\\\ \n'
            '\\hline\n'
            'Tỉ số đồng dạng & \\multicolumn{2}{|c|}{$k = %s$} \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (AH, k_str)
        )

        noidungcauhoi = (
            '''Cho $\\triangle ABC \\backsim \\triangle DEF$ theo tỉ số đồng dạng $k = %s$. Gọi $AH$ và $DK$ lần lượt là các đường cao tương ứng của $\\triangle ABC$ và $\\triangle DEF$ (như bảng tóm tắt dưới đây).\\n%s'''
            % (k_str, tabular_info)
        )

        nb_da_1_d = '\\True $\\triangle AHB \\backsim \\triangle DKE$'
        nb_da_1_s = '$\\triangle AHB \\backsim \\triangle DEK$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True Tỉ số $\\frac{DK}{AH}$ bằng $%s$' % k_inv_str
        th_da_1_s = 'Tỉ số $\\frac{DK}{AH}$ bằng $%s$' % k_str
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Độ dài đường cao $DK$ bằng $%s\\text{ cm}$' % DK
        vd_da_1_s = 'Độ dài đường cao $DK$ bằng $%s\\text{ cm}$' % (DK + 2)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Nếu hiệu diện tích của $\\triangle DEF$ và $\\triangle ABC$ là $%s\\text{ cm}^2$ thì diện tích $\\triangle ABC$ bằng $%s\\text{ cm}^2$' % (hieu_S, S_ABC)
        vdc_da_1_s = 'Nếu hiệu diện tích của $\\triangle DEF$ và $\\triangle ABC$ là $%s\\text{ cm}^2$ thì diện tích $\\triangle ABC$ bằng $%s\\text{ cm}^2$' % (hieu_S, S_ABC + hieu_S)
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Vì $\\triangle ABC \\backsim \\triangle DEF$ nên $\\widehat{B} = \\widehat{E}$. Hai tam giác vuông $\\triangle AHB$ (vuông tại $H$) và $\\triangle DKE$ (vuông tại $K$) có $\\widehat{B} = \\widehat{E}$ nên $\\triangle AHB \\backsim \\triangle DKE$ (một cặp góc nhọn bằng nhau).'''
        )
        loigiai_th_1 = (
            '''Vì $\\triangle AHB \\backsim \\triangle DKE$ theo tỉ số đồng dạng $k = \\frac{AB}{DE} = %s$ nên $\\frac{AH}{DK} = %s$, suy ra $\\frac{DK}{AH} = %s$.'''
            % (k_str, k_str, k_inv_str)
        )
        loigiai_vd_1 = (
            '''Từ $\\frac{DK}{AH} = %s$ suy ra $DK = AH \\cdot %s = %s \\cdot %s = %s\\text{ cm}$.'''
            % (k_inv_str, k_inv_str, AH, k_inv_str, DK)
        )
        loigiai_vdc_1 = (
            '''Tỉ số diện tích của hai tam giác đồng dạng bằng bình phương tỉ số đồng dạng nên $\\frac{S_{ABC}}{S_{DEF}} = k^2 = %s$. \\ Theo tính chất tỉ lệ thức, ta có $\\frac{S_{ABC}}{%s} = \\frac{S_{DEF}}{%s} = \\frac{S_{DEF} - S_{ABC}}{%s - %s} = \\frac{%s}{%s} = 2$. \\ Suy ra $S_{ABC} = 2 \\cdot %s = %s\\text{ cm}^2$.'''
            % (k_sq_str, p**2, q**2, q**2, p**2, hieu_S, q**2 - p**2, p**2, S_ABC)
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
