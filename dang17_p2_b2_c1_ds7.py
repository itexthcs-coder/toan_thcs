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


def _fmt_dec(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        f_val = float(val)
        if round(f_val, 6) == f_val:
            s = ('%g' % f_val).replace('.', ',')
            return s
        return '\\frac{%s}{%s}' % (val.numerator, val.denominator)
    s = ('%g' % val) if isinstance(val, float) else str(val)
    return s.replace('.', ',')

def _fmt_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    if fr.numerator < 0:
        return '-\\frac{%s}{%s}' % (abs(fr.numerator), fr.denominator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)

def _fmt_signed_frac(fr):
    if fr.denominator == 1:
        return str(fr.numerator)
    return '\\frac{%s}{%s}' % (fr.numerator, fr.denominator)
def bt_dang17_p2_b2_c1_ds7(self):
    # Dạng 17: Bài toán thực tế - Độ cao tương đối dưới mực nước biển (kèm hình TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d0_int = random.randint(135, 165)
        d0_dec = random.choice([2, 4, 6, 8])
        fr_d0 = Fraction(-(d0_int * 10 + d0_dec), 10)

        noi_ng = random.randint(30, 45)
        noi_tu = random.choice([1, 2, 3, 4])
        fr_noi = Fraction(noi_ng * 5 + noi_tu, 5)

        lan_ng = random.randint(18, 28)
        lan_dec = random.choice([2, 4, 6, 8])
        fr_lan = Fraction(lan_ng * 10 + lan_dec, 10)

        pos1 = fr_d0 + fr_noi
        pos2 = pos1 - fr_lan
        chenh = abs(fr_d0) - abs(pos2)

        tikz_sea = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[line width=1pt] (0,0) -- (5,0) node[right] {Mực nước biển ($0$ m)};\n'
            '\\draw[line width=1pt, dashed] (2.5,0) -- (2.5,-3);\n'
            '\\fill (2.5,-3) circle (1pt) node[below] {Vị trí ban đầu ($%s$ m)};\n'
            '\\fill (2.5,-1.5) circle (1pt) node[right] {Nổi lên};\n'
            '\\fill (2.5,-2.3) circle (1pt) node[left] {Lặn xuống};\n'
            '\\draw[->, line width=1pt] (2.8,-3) -- (2.8,-1.5);\n'
            '\\draw[->, line width=1pt] (2.2,-1.5) -- (2.2,-2.3);\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % _fmt_dec(fr_d0)

        noidungcauhoi = ('''Một tàu ngầm nghiên cứu khoa học đang ở độ cao $%s$ m so với mực nước biển. Để khảo sát rạn san hô, tàu nổi lên thêm $%s\\frac{%s}{5}$ m, sau đó lại lặn sâu xuống thêm $%s$ m (quy ước độ cao dưới mực nước biển mang dấu âm).\\
%s''' % (_fmt_dec(fr_d0), noi_ng, noi_tu, _fmt_dec(fr_lan), tikz_sea))

        m1_d = '\\True Độ cao tàu nổi lên thêm $%s\\frac{%s}{5}$ m viết dưới dạng số thập phân là $%s$ m' % (noi_ng, noi_tu, _fmt_dec(fr_noi))
        m1_s = 'Độ cao tàu nổi lên thêm $%s\\frac{%s}{5}$ m viết dưới dạng số thập phân là $%s$ m' % (noi_ng, noi_tu, _fmt_dec(Fraction(noi_ng * 10 + noi_tu, 10)))
        lg_m1_d = '''Ta có $%s\\frac{%s}{5} = %s + %s = %s$ (m). Do đó mệnh đề đúng.''' % (noi_ng, noi_tu, noi_ng, _fmt_dec(Fraction(noi_tu, 5)), _fmt_dec(fr_noi))
        lg_m1_s = '''Ta có $\\frac{%s}{5} = %s$ nên $%s\\frac{%s}{5} = %s$ m. Do đó mệnh đề sai.''' % (noi_tu, _fmt_dec(Fraction(noi_tu, 5)), noi_ng, noi_tu, _fmt_dec(fr_noi))

        m2_d = '\\True Sau khi nổi lên đợt thứ nhất, tàu ngầm ở độ cao $%s$ m so với mực nước biển' % _fmt_dec(pos1)
        m2_s = 'Sau khi nổi lên đợt thứ nhất, tàu ngầm ở độ cao $%s$ m so với mực nước biển' % _fmt_dec(fr_d0 - fr_noi)
        lg_m2_d = '''Nổi lên thêm tức là cộng thêm $%s$ m: $%s + %s = %s$ (m). Do đó mệnh đề đúng.''' % (_fmt_dec(fr_noi), _fmt_dec(fr_d0), _fmt_dec(fr_noi), _fmt_dec(pos1))
        lg_m2_s = '''Khi tàu nổi lên, độ cao tăng thêm nên ta phải thực hiện phép cộng: $%s + %s = %s$ (m). Do đó mệnh đề sai.''' % (_fmt_dec(fr_d0), _fmt_dec(fr_noi), _fmt_dec(pos1))

        m3_d = '\\True Sau khi kết thúc hai lần di chuyển, vị trí cuối cùng của tàu ngầm có độ cao là $%s$ m' % _fmt_dec(pos2)
        m3_s = 'Sau khi kết thúc hai lần di chuyển, vị trí cuối cùng của tàu ngầm có độ cao là $%s$ m' % _fmt_dec(pos1 + fr_lan)
        lg_m3_d = '''Sau đó tàu lặn sâu xuống thêm $%s$ m nên độ cao cuối cùng là $%s - %s = %s$ (m). Do đó mệnh đề đúng.''' % (_fmt_dec(fr_lan), _fmt_dec(pos1), _fmt_dec(fr_lan), _fmt_dec(pos2))
        lg_m3_s = '''Khi tàu lặn sâu xuống, độ cao giảm đi nên ta phải trừ đi $%s$ m: $%s - %s = %s$ (m). Do đó mệnh đề sai.''' % (_fmt_dec(fr_lan), _fmt_dec(pos1), _fmt_dec(fr_lan), _fmt_dec(pos2))

        if chenh > 0:
            m4_d = '\\True Khoảng cách từ vị trí cuối cùng của tàu ngầm đến mực nước biển ngắn hơn so với vị trí ban đầu là $%s$ m' % _fmt_dec(chenh)
            m4_s = 'Khoảng cách từ vị trí cuối cùng của tàu ngầm đến mực nước biển dài hơn so với vị trí ban đầu là $%s$ m' % _fmt_dec(chenh)
            lg_m4_d = '''Ban đầu tàu cách mực nước biển $%s$ m, lúc sau cách $%s$ m, ngắn hơn $%s - %s = %s$ (m). Do đó mệnh đề đúng.''' % (_fmt_dec(abs(fr_d0)), _fmt_dec(abs(pos2)), _fmt_dec(abs(fr_d0)), _fmt_dec(abs(pos2)), _fmt_dec(chenh))
            lg_m4_s = '''Lúc sau tàu cách mực nước biển $%s$ m $< %s$ m (ban đầu) nên khoảng cách ngắn hơn $%s$ m. Do đó mệnh đề sai.''' % (_fmt_dec(abs(pos2)), _fmt_dec(abs(fr_d0)), _fmt_dec(chenh))
        else:
            m4_d = '\\True Khoảng cách từ vị trí cuối cùng của tàu ngầm đến mực nước biển dài hơn hoặc bằng so với vị trí ban đầu'
            m4_s = 'Khoảng cách từ vị trí cuối cùng của tàu ngầm đến mực nước biển ngắn hơn so với vị trí ban đầu'
            lg_m4_d = '''Ban đầu tàu cách mực nước biển $%s$ m, lúc sau cách $%s$ m $\\ge %s$ m. Do đó mệnh đề đúng.''' % (_fmt_dec(abs(fr_d0)), _fmt_dec(abs(pos2)), _fmt_dec(abs(fr_d0)))
            lg_m4_s = '''Lúc sau tàu cách mực nước biển $%s$ m $\\ge %s$ m (ban đầu). Do đó mệnh đề sai.''' % (_fmt_dec(abs(pos2)), _fmt_dec(abs(fr_d0)))

        list_m1, list_m2, list_m3, list_m4 = [m1_d, m1_s], [m2_d, m2_s], [m3_d, m3_s], [m4_d, m4_s]
        while True:
            i1, i2, i3, i4 = random.choice([0,1]), random.choice([0,1]), random.choice([0,1]), random.choice([0,1])
            ans_list = [list_m1[i1], list_m2[i2], list_m3[i3], list_m4[i4]]
            sol_list = [lg_m1_d if i1==0 else lg_m1_s, lg_m2_d if i2==0 else lg_m2_s, lg_m3_d if i3==0 else lg_m3_s, lg_m4_d if i4==0 else lg_m4_s]
            if 1 <= sum('\\True' in a for a in ans_list) <= 3:
                break
        combined = list(zip(ans_list, sol_list))
        random.shuffle(combined)
        sh_ans, sh_sol = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sh_ans[0]) + '}\n'
               '{' + str(sh_ans[1]) + '}\n'
               '{' + str(sh_ans[2]) + '}\n'
               '{' + str(sh_ans[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(sh_sol[0]) + '\n'
               '\\item ' + str(sh_sol[1]) + '\n'
               '\\item ' + str(sh_sol[2]) + '\n'
               '\\item ' + str(sh_sol[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
