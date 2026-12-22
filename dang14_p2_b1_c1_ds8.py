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


def bt_dang14_p2_b1_c1_ds8(self):
    # Dạng 14: So sánh bậc, tính đồng dạng và nhân hai đơn thức ba biến hệ số phân số
    pos_fracs = [(2, 3), (3, 4), (3, 5), (4, 5), (5, 6), (2, 5), (5, 8)]
    neg_fracs = [(-9, 4), (-8, 9), (-10, 9), (-15, 8), (-6, 5), (-9, 10), (-3, 4)]
    while True:
        tu1, mau1 = random.choice(pos_fracs)
        tu2, mau2 = random.choice(neg_fracs)
        hs_tich = Rational(tu1, mau1) * Rational(tu2, mau2)
        if abs(hs_tich) != 1:
            break

    bac_moi = random.choice([5, 6, 7, 8])
    combos = [(a, b, bac_moi - a - b) for a in range(1, bac_moi - 1) for b in range(1, bac_moi - a) if bac_moi - a - b >= 1]
    (a1, b1, c1), (a2, b2, c2) = random.sample(combos, 2)
    bac_tich = bac_moi * 2

    def fmt_vp(v, e):
        return v if e == 1 else '%s^{%s}' % (v, e)

    var_e = '%s%s%s' % (fmt_vp('x', a1), fmt_vp('y', b1), fmt_vp('z', c1))
    var_f = '%s%s%s' % (fmt_vp('x', a2), fmt_vp('y', b2), fmt_vp('z', c2))
    var_ef = '%s%s%s' % (fmt_vp('x', a1 + a2), fmt_vp('y', b1 + b2), fmt_vp('z', c1 + c2))

    noidungcauhoi = ('Cho hai đơn thức $E = \\frac{%s}{%s}%s$ và $F = -\\frac{%s}{%s}%s$.'
                     % (tu1, mau1, var_e, abs(tu2), mau2, var_f))

    nb_da_1_d = '\\True Bậc của đơn thức $E$ và bậc của đơn thức $F$ đều bằng $%s$' % bac_moi
    nb_da_1_s = 'Bậc của đơn thức $E$ lớn hơn bậc của đơn thức $F$'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = ('Bậc của $E$ là $%s + %s + %s = %s$; bậc của $F$ là $%s + %s + %s = %s$. Vậy cả hai đều có bậc bằng $%s$.'
                    % (a1, b1, c1, bac_moi, a2, b2, c2, bac_moi, bac_moi))

    th_da_1_d = '\\True Hai đơn thức $E$ và $F$ không phải là hai đơn thức đồng dạng'
    th_da_1_s = 'Hai đơn thức $E$ và $F$ là hai đơn thức đồng dạng vì có cùng bậc'
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = ('Phần biến của $E$ là $%s$ khác với phần biến của $F$ là $%s$ nên $E$ và $F$ không đồng dạng.'
                    % (var_e, var_f))

    vd_da_1_d = '\\True Tích $E \\cdot F$ là một đơn thức thu gọn có hệ số bằng $%s$' % latex(hs_tich)
    vd_da_1_s = 'Tích $E \\cdot F$ là một đơn thức thu gọn có hệ số bằng $%s$' % latex(-hs_tich)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = ('Ta có: $E \\cdot F = \\left(\\frac{%s}{%s} \\cdot \\left(-\\frac{%s}{%s}\\right)\\right)(%s \\cdot %s)(%s \\cdot %s)(%s \\cdot %s) = %s%s$. Hệ số của $E \\cdot F$ là $%s$.'
                    % (tu1, mau1, abs(tu2), mau2,
                       fmt_vp('x', a1), fmt_vp('x', a2),
                       fmt_vp('y', b1), fmt_vp('y', b2),
                       fmt_vp('z', c1), fmt_vp('z', c2),
                       latex(hs_tich), var_ef, latex(hs_tich)))

    vdc_da_1_d = '\\True Bậc của đơn thức tích $E \\cdot F$ bằng $%s$' % bac_tich
    vdc_da_1_s = 'Bậc của đơn thức tích $E \\cdot F$ bằng $%s$' % bac_moi
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = ('Đơn thức thu gọn $E \\cdot F = %s%s$ có bậc bằng $%s + %s + %s = %s$.'
                     % (latex(hs_tich), var_ef, a1 + a2, b1 + b2, c1 + c2, bac_tich))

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

    combined = list(zip([nb_da_1, th_da_1, vd_da_1, vdc_da_1],
                        [loigiai_nb_1, loigiai_th_1, loigiai_vd_1, loigiai_vdc_1]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
