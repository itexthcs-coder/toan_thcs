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
def bt_dang7_p2_b4_c9_hh8(self):
    # Dạng 7: Hai tam giác vuông có góc nhọn phụ nhau trong hình chữ nhật
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        cfg = random.choice([(8, 6, 3), (10, 8, 4), (12, 9, 3), (15, 10, 5)])
        AB, BC, AE = cfg
        BE = AB - AE
        BF_val = Fraction(AE * BE, BC)
        BF_str = fmt_num(float(BF_val))
        S_DEF = Fraction(1, 2) * Fraction(BC**2 + AE**2) * Fraction(BE, BC)
        S_DEF_str = fmt_num(float(S_DEF))
        S_sai_str = fmt_num(float(S_DEF) + 5)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4.5,0);\n'
            '\\coordinate (C) at (4.5,3);\n'
            '\\coordinate (D) at (0,3);\n'
            '\\coordinate (E) at (1.8,0);\n'
            '\\coordinate (F) at (4.5,1.62);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle (D)--(E)--(F)--cycle;\n'
            '\\draw[line width=1pt] (0,0.22)--(0.22,0.22)--(0.22,0);\n'
            '\\draw[line width=1pt] (4.28,0)--(4.28,0.22)--(4.5,0.22);\n'
            '\\draw[line width=1pt] ($(E)!0.22cm!(D)$)--($($(E)!0.22cm!(D)$)+($(E)!0.22cm!(F)$)-(E)$)--($(E)!0.22cm!(F)$);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (E) circle (1pt) node[below] {$E$};\n'
            '\\fill (F) circle (1pt) node[right] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Lấy điểm $E$ trên cạnh $AB$ sao cho $AE = %s\\text{ cm}$. Đường thẳng qua $E$ vuông góc với $DE$ cắt cạnh $BC$ tại $F$.\\n%s'''
            % (AB, BC, AE, hinh_ve)
        )

        nb_da_1_d = '\\True $\\widehat{AED} = \\widehat{BFE}$'
        nb_da_1_s = '$\\widehat{AED} = \\widehat{BEF}$'
        list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

        th_da_1_d = '\\True $\\triangle DAE \\backsim \\triangle EBF$'
        th_da_1_s = '$\\triangle DAE \\backsim \\triangle FBE$'
        list_th_da_1 = [th_da_1_d, th_da_1_s]

        vd_da_1_d = '\\True Độ dài đoạn thẳng $BF$ bằng $%s\\text{ cm}$' % BF_str
        vd_da_1_s = 'Độ dài đoạn thẳng $BF$ bằng $%s\\text{ cm}$' % fmt_num(float(BF_val) + 1)
        list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

        vdc_da_1_d = '\\True Diện tích tam giác $DEF$ bằng $%s\\text{ cm}^2$' % S_DEF_str
        vdc_da_1_s = 'Diện tích tam giác $DEF$ bằng $%s\\text{ cm}^2$' % S_sai_str
        list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

        loigiai_nb_1 = (
            '''Vì $DE \\perp EF$ tại $E$ nên $\\widehat{AED} + \\widehat{BEF} = 90^\\circ$. \\ Mặt khác, $\\triangle EBF$ vuông tại $B$ nên $\\widehat{BFE} + \\widehat{BEF} = 90^\\circ$. \\ Suy ra $\\widehat{AED} = \\widehat{BFE}$.'''
        )
        loigiai_th_1 = (
            '''Xét hai tam giác vuông $\\triangle DAE$ (vuông tại $A$) và $\\triangle EBF$ (vuông tại $B$) có $\\widehat{AED} = \\widehat{BFE}$ (chứng minh trên). \\ Vậy $\\triangle DAE \\backsim \\triangle EBF$ (một cặp góc nhọn bằng nhau).'''
        )
        loigiai_vd_1 = (
            '''Ta có $BE = AB - AE = %s - %s = %s\\text{ cm}$ và $DA = BC = %s\\text{ cm}$. \\ Vì $\\triangle DAE \\backsim \\triangle EBF$ nên $\\frac{BF}{AE} = \\frac{BE}{DA}$. \\ Suy ra $BF = \\frac{AE \\cdot BE}{DA} = \\frac{%s \\cdot %s}{%s} = %s\\text{ cm}$.'''
            % (AB, AE, BE, BC, AE, BE, BC, BF_str)
        )
        loigiai_vdc_1 = (
            '''Áp dụng định lí Pythagore: $DE^2 = DA^2 + AE^2 = %s^2 + %s^2 = %s$. \\ Vì $\\triangle DAE \\backsim \\triangle EBF$ theo tỉ số $k = \\frac{DA}{BE} = \\frac{%s}{%s}$ nên $EF = DE \\cdot \\frac{%s}{%s}$. \\ Do đó $S_{DEF} = \\frac{1}{2} DE \\cdot EF = \\frac{1}{2} DE^2 \\cdot \\frac{%s}{%s} = %s\\text{ cm}^2$.'''
            % (BC, AE, BC**2 + AE**2, BC, BE, BE, BC, BE, BC, S_DEF_str)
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
