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
import random
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP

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


def bt_dang1_p2_b4_c9_hh8(self):
    # Dạng 1: Tam giác vuông và đường thẳng vuông góc cạnh huyền (Trường hợp góc nhọn)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        k_scale = random.choice([2, 3, 4])
        AB = 3 * k_scale
        AC = 4 * k_scale
        BC = 5 * k_scale
        MC = random.choice([int(AC * 0.75), int(AC * 0.5)])
        if MC >= BC:
            MC = 3 * k_scale
        BM = BC - MC

        k_rutgon = Fraction(MC, AC)
        MN_val = Fraction(AB * MC, AC)
        MN_str = fmt_num(float(MN_val))
        k_str = fmt_frac(k_rutgon)

        k_sai_val = Fraction(BM, BC)
        k_sai_str = fmt_frac(k_sai_val)
        MN_sai_str = fmt_num(float(MN_val) + 1.5)

        hinh_ve = (
            '\n\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (M) at ($(C)!0.6!(B)$);\n'
            '\\coordinate (N) at ($(C)!0.45!(A)$);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(N);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\draw[line width=1pt] ($(M)!0.2cm!(B)$)--($($(M)!0.2cm!(B)$)+($(M)!0.2cm!(N)$)-(M)$)--($(M)!0.2cm!(N)$);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (N) circle (1pt) node[below] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho $\\triangle ABC$ vuông tại $A$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$. Trên cạnh $BC$ lấy điểm $M$ sao cho $BM = %s\\text{ cm}$. Qua $M$ kẻ đường thẳng vuông góc với $BC$, cắt cạnh $AC$ tại $N$.%s'''
            % (AB, AC, BM, hinh_ve)
        )

        # Ghép cặp (Mệnh đề, Lời giải tương ứng) để đảm bảo đúng/sai khớp với lời giải
        nb_pair_d = (
            '\\True $\\triangle MNC \\backsim \\triangle ABC$',
            '''Xét hai tam giác vuông $\\triangle MNC$ (vuông tại $M$) và $\\triangle ABC$ (vuông tại $A$) có góc nhọn $\\widehat{C}$ chung. \\\\ Do đó $\\triangle MNC \\backsim \\triangle ABC$ (một cặp góc nhọn bằng nhau).'''
        )
        nb_pair_s = (
            '$\\triangle NMC \\backsim \\triangle ABC$',
            '''Sai. Xét hai tam giác vuông $\\triangle MNC$ (vuông tại $M$) và $\\triangle ABC$ (vuông tại $A$) có góc nhọn $\\widehat{C}$ chung nên $\\triangle MNC \\backsim \\triangle ABC$ (đỉnh $M$ tương ứng với đỉnh $A$).'''
        )

        th_pair_d = (
            '\\True Độ dài cạnh huyền $BC$ bằng $%s\\text{ cm}$' % BC,
            '''Áp dụng định lí Pythagore vào $\\triangle ABC$ vuông tại $A$, ta có: \\\\ $BC^2 = AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s$. \\\\ Suy ra $BC = %s\\text{ cm}$.'''
            % (AB, AC, AB**2, AC**2, BC**2, BC)
        )
        th_pair_s = (
            'Độ dài cạnh huyền $BC$ bằng $%s\\text{ cm}$' % (BC + 2),
            '''Sai. Áp dụng định lí Pythagore vào $\\triangle ABC$ vuông tại $A$, ta có: \\\\ $BC^2 = AB^2 + AC^2 = %s^2 + %s^2 = %s + %s = %s$. \\\\ Suy ra $BC = %s\\text{ cm}$.'''
            % (AB, AC, AB**2, AC**2, BC**2, BC)
        )

        vd_pair_d = (
            '\\True Tỉ số đồng dạng của $\\triangle MNC$ và $\\triangle ABC$ là $%s$' % k_str,
            '''Ta có $MC = BC - BM = %s - %s = %s\\text{ cm}$. \\\\ Vì $\\triangle MNC \\backsim \\triangle ABC$ nên tỉ số đồng dạng là $k = \\frac{MC}{AC} = \\frac{%s}{%s} = %s$.'''
            % (BC, BM, MC, MC, AC, k_str)
        )
        vd_pair_s = (
            'Tỉ số đồng dạng của $\\triangle MNC$ và $\\triangle ABC$ là $%s$' % k_sai_str,
            '''Sai. Ta có $MC = BC - BM = %s - %s = %s\\text{ cm}$. \\\\ Vì $\\triangle MNC \\backsim \\triangle ABC$ nên tỉ số đồng dạng là $k = \\frac{MC}{AC} = \\frac{%s}{%s} = %s$.'''
            % (BC, BM, MC, MC, AC, k_str)
        )

        vdc_pair_d = (
            '\\True Độ dài đoạn thẳng $MN$ bằng $%s\\text{ cm}$' % MN_str,
            '''Vì $\\triangle MNC \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = %s$ nên $\\frac{MN}{AB} = %s$. \\\\ Suy ra $MN = AB \\cdot %s = %s \\cdot %s = %s\\text{ cm}$.'''
            % (k_str, k_str, k_str, AB, k_str, MN_str)
        )
        vdc_pair_s = (
            'Độ dài đoạn thẳng $MN$ bằng $%s\\text{ cm}$' % MN_sai_str,
            '''Sai. Vì $\\triangle MNC \\backsim \\triangle ABC$ theo tỉ số đồng dạng $k = %s$ nên $\\frac{MN}{AB} = %s$. \\\\ Suy ra $MN = AB \\cdot %s = %s \\cdot %s = %s\\text{ cm}$.'''
            % (k_str, k_str, k_str, AB, k_str, MN_str)
        )

        while True:
            c_nb = random.choice([nb_pair_d, nb_pair_s])
            c_th = random.choice([th_pair_d, th_pair_s])
            c_vd = random.choice([vd_pair_d, vd_pair_s])
            c_vdc = random.choice([vdc_pair_d, vdc_pair_s])
            chosen = [c_nb, c_th, c_vd, c_vdc]
            true_count = sum('\\True' in item[0] for item in chosen)
            if 1 <= true_count <= 3:
                break

        # Nếu muốn xáo trộn thứ tự 4 ý a, b, c, d thì mở comment dòng dưới:
        # random.shuffle(chosen)

        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn\n'
            '{' + chosen[0][0] + '}\n'
            '{' + chosen[1][0] + '}\n'
            '{' + chosen[2][0] + '}\n'
            '{' + chosen[3][0] + '}\n'
            '\\loigiai{\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item ' + chosen[0][1] + '\n'
            '\\item ' + chosen[1][1] + '\n'
            '\\item ' + chosen[2][1] + '\n'
            '\\item ' + chosen[3][1] + '\n'
            '\\end{enumEX}}\n'
            '\\end{ex}\n'
            '\\end{minipage}\n\n'
        )
        return content