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
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang8_p2_b3_c4_hh7(self):
    # Dạng 8: Kết hợp định lí tổng ba góc của tam giác với trường hợp g.c.g
    bc = random.choice([7, 8, 9, 10])
    goc_b = random.choice([50, 55, 60])
    goc_a = random.choice([65, 70, 75])
    goc_c = 180 - goc_b - goc_a
    goc_d_sai = goc_a - 10
    tong = random.choice([14, 16, 18])
    hieu = random.choice([2, 4])
    de_val = (tong + hieu) // 2
    df_val = (tong - hieu) // 2

    tikz_hinh = (
        '\\begin{center}'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]'
        '\\coordinate (B) at (0,0);'
        '\\coordinate (C) at (3.2,0);'
        '\\coordinate (A) at (1.3,2.3);'
        '\\coordinate (E) at (4.8,0);'
        '\\coordinate (F) at (8.0,0);'
        '\\coordinate (D) at (6.1,2.3);'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E)--(F)--cycle;'
        '\\fill (A) circle (1pt) node[above] {$A$};'
        '\\fill (B) circle (1pt) node[below left] {$B$};'
        '\\fill (C) circle (1pt) node[below right] {$C$};'
        '\\fill (D) circle (1pt) node[above] {$D$};'
        '\\fill (E) circle (1pt) node[below left] {$E$};'
        '\\fill (F) circle (1pt) node[below right] {$F$};'
        '\\end{tikzpicture}'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hai tam giác $ABC$ và $DEF$ có $BC = EF = %s\\text{ cm}$, $\\widehat{B} = \\widehat{E} = %s^\\circ$.%s'
        % (bc, goc_b, tikz_hinh)
    )

    # Ý 1 (Nhận biết)
    nb_da_1_d = '\\True Nếu $\\widehat{A} = \\widehat{D} = %s^\\circ$ thì $\\widehat{C} = \\widehat{F} = %s^\\circ$' % (goc_a, goc_c)
    nb_da_1_s = 'Nếu $\\widehat{A} = \\widehat{D} = %s^\\circ$ thì $\\widehat{C} = \\widehat{F} = %s^\\circ$' % (goc_a, goc_c + 10)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1 = (
        'Áp dụng định lí tổng ba góc trong một tam giác, ta có $\\widehat{C} = 180^\\circ - \\widehat{A} - \\widehat{B} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ$ và $\\widehat{F} = 180^\\circ - \\widehat{D} - \\widehat{E} = %s^\\circ$.'
        % (goc_a, goc_b, goc_c, goc_c)
    )
    list_nb_2 = [loigiai_nb_1]

    # Ý 2 (Thông hiểu)
    th_da_1_d = '\\True Nếu $\\widehat{A} = %s^\\circ$ và $\\widehat{F} = %s^\\circ$ thì $\\triangle ABC = \\triangle DEF$ theo trường hợp góc - cạnh - góc' % (goc_a, goc_c)
    th_da_1_s = 'Nếu $\\widehat{A} = %s^\\circ$ và $\\widehat{F} = %s^\\circ$ thì hai tam giác $ABC$ và $DEF$ không bằng nhau' % (goc_a, goc_c)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1 = (
        'Ta tính được $\\widehat{C} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ = \\widehat{F}$.\\\\ '
        'Xét $\\triangle ABC$ và $\\triangle DEF$ có $\\widehat{B} = \\widehat{E} = %s^\\circ$, $BC = EF = %s\\text{ cm}$, $\\widehat{C} = \\widehat{F} = %s^\\circ$. Vậy $\\triangle ABC = \\triangle DEF$ (g.c.g).'
        % (goc_a, goc_b, goc_c, goc_b, bc, goc_c)
    )
    list_th_2 = [loigiai_th_1]

    # Ý 3 (Vận dụng)
    vd_da_1_d = '\\True Nếu $\\widehat{C} = %s^\\circ$ và $\\widehat{D} = %s^\\circ$ thì hai tam giác $ABC$ và $DEF$ không bằng nhau' % (goc_c, goc_d_sai)
    vd_da_1_s = 'Nếu $\\widehat{C} = %s^\\circ$ và $\\widehat{D} = %s^\\circ$ thì $\\triangle ABC = \\triangle DEF$ theo trường hợp góc - cạnh - góc' % (goc_c, goc_d_sai)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1 = (
        'Ta có $\\widehat{A} = 180^\\circ - %s^\\circ - %s^\\circ = %s^\\circ \\neq \\widehat{D}$ ($%s^\\circ$), nên hai tam giác $ABC$ và $DEF$ không có các góc tương ứng bằng nhau và không bằng nhau.'
        % (goc_b, goc_c, goc_a, goc_d_sai)
    )
    list_vd_2 = [loigiai_vd_1]

    # Ý 4 (Vận dụng cao)
    vdc_da_1_d = '\\True Khi $\\triangle ABC = \\triangle DEF$ và biết $AB + AC = %s\\text{ cm}$, $DE - DF = %s\\text{ cm}$ thì độ dài cạnh $DE$ bằng $%s\\text{ cm}$' % (tong, hieu, de_val)
    vdc_da_1_s = 'Khi $\\triangle ABC = \\triangle DEF$ và biết $AB + AC = %s\\text{ cm}$, $DE - DF = %s\\text{ cm}$ thì độ dài cạnh $DE$ bằng $%s\\text{ cm}$' % (tong, hieu, df_val)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1 = (
        'Vì $\\triangle ABC = \\triangle DEF$ nên $DE = AB$ và $DF = AC$. Do đó $DE + DF = AB + AC = %s\\text{ cm}$.\\\\ '
        'Kết hợp với $DE - DF = %s\\text{ cm}$, ta tính được $DE = \\dfrac{%s + %s}{2} = %s\\text{ cm}$.'
        % (tong, hieu, tong, hieu, de_val)
    )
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
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_th[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n' +
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n' +
               '\\end{enumEX}} \n' +
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
