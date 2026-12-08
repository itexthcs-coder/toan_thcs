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

def fmt_vn(val):
    if isinstance(val, int):
        return str(val)
    if isinstance(val, float):
        if val.is_integer():
            return str(int(val))
        s = ('%.6f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    if isinstance(val, Decimal):
        s = str(val.normalize())
        if 'E' in s or 'e' in s:
            s = ('%f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')
    return str(val).replace('.', ',')

def round_vn(val, digits=1):
    q = Decimal('1') if digits == 0 else Decimal('0.' + '0' * (digits - 1) + '1')
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    return fmt_vn(d)

def draw_pie_tikz(sectors, radius=2.2, show_ticks=0):
    lines = []
    lines.append('\\begin{center}')
    lines.append('\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]')
    lines.append('\\coordinate (O) at (0,0);')
    lines.append('\\draw[line width=1pt, color=black] (O) circle (%scm);' % radius)
    lines.append('\\fill[color=black] (O) circle (1pt);')
    if show_ticks > 0:
        step = 360.0 / show_ticks
        for i in range(show_ticks):
            ang = 90 - i * step
            lines.append('\\draw[line width=1pt, dashed, color=black] (O) -- (%s:%scm);' % (round(ang, 2), radius))
    curr_angle = 90.0
    for pct, label in sectors:
        sweep = pct * 3.6
        mid_angle = curr_angle - sweep / 2.0
        end_angle = curr_angle - sweep
        if show_ticks == 0:
            lines.append('\\draw[line width=1pt, color=black] (O) -- (%s:%scm);' % (round(curr_angle, 2), radius))
        if label:
            r_lbl = radius * 0.62 if pct >= 8 else radius * 1.22
            lines.append('\\node[color=black] at (%s:%scm) {%s};' % (round(mid_angle, 2), round(r_lbl, 2), label))
        curr_angle = end_angle
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\\n'.join(lines)

def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)


def bt_dang17_p2_b2_c5_ds7(self):
    # Dạng 17 (Thực tế): Cơ cấu sử dụng đất nông nghiệp và chuyển đổi cây trồng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        tot_ha = random.choice([4500, 5000, 6000])
        ha_aq = int(tot_ha * 28 / 100)
        diff_rau_cn = int(tot_ha * (12 - 8) / 100)
        move_ha = int(tot_ha * 0.04)

        sectors = [
            (52, 'Lúa: $52\\%%$'),
            (28, 'Cây ăn quả: $28\\%%$'),
            (12, 'Rau màu: $12\\%%$'),
            (8, 'Công nghiệp: $8\\%%$')
        ]
        tikz_code = draw_pie_tikz(sectors, radius=2.1)

        noidungcauhoi = ('''Theo báo cáo thống kê nông nghiệp của một huyện có tổng diện tích đất canh tác là $%s\\text{ ha}$, biểu đồ hình quạt tròn thể hiện cơ cấu cây trồng gồm: Cây lúa ($52\\%%$), Cây ăn quả ($28\\%%$), Cây rau màu ($12\\%%$), Cây công nghiệp ngắn ngày ($8\\%%$).
%s''' % ('{:,}'.format(tot_ha).replace(',', '\\,'), tikz_code))

        da_1_d = '\\True Cây lúa là cây trồng chủ lực vì hình quạt biểu diễn nó lớn hơn một nửa diện tích hình tròn'
        da_1_s = 'Cây lúa chiếm chưa tới một nửa diện tích đất canh tác của huyện'
        list_da_1 = [da_1_d, da_1_s]
        lg_1 = ('''Cây lúa chiếm $52\\%% > 50\\%%$ nên hình quạt biểu diễn cây lúa lớn hơn một nửa diện tích hình tròn.''')

        da_2_d = '\\True Diện tích trồng cây ăn quả của huyện là $%s\\text{ ha}$' % ('{:,}'.format(ha_aq).replace(',', '\\,'))
        da_2_s = 'Diện tích trồng cây ăn quả của huyện là $%s\\text{ ha}$' % ('{:,}'.format(ha_aq + 100).replace(',', '\\,'))
        list_da_2 = [da_2_d, da_2_s]
        lg_2 = ('''Diện tích trồng cây ăn quả là $%s \\cdot 28\\%% = %s\\text{ (ha)}$.''' % ('{:,}'.format(tot_ha).replace(',', '\\,'), '{:,}'.format(ha_aq).replace(',', '\\,')))

        da_3_d = '\\True Diện tích trồng cây rau màu nhiều hơn diện tích trồng cây công nghiệp ngắn ngày là $%s\\text{ ha}$' % diff_rau_cn
        da_3_s = 'Diện tích trồng cây rau màu nhiều hơn diện tích trồng cây công nghiệp ngắn ngày là $%s\\text{ ha}$' % (diff_rau_cn + 40)
        list_da_3 = [da_3_d, da_3_s]
        lg_3 = ('''Cây rau màu nhiều hơn cây công nghiệp ngắn ngày là $12\\%% - 8\\%% = 4\\%%$, tương ứng với diện tích là $%s \\cdot 4\\%% = %s\\text{ (ha)}$.''' % ('{:,}'.format(tot_ha).replace(',', '\\,'), diff_rau_cn))

        da_4_d = '\\True Nếu địa phương chuyển đổi $%s\\text{ ha}$ đất trồng lúa sang trồng cây ăn quả thì tỉ lệ đất trồng cây ăn quả mới sẽ là $32\\%%$' % move_ha
        da_4_s = 'Nếu địa phương chuyển đổi $%s\\text{ ha}$ đất trồng lúa sang trồng cây ăn quả thì tỉ lệ đất trồng cây ăn quả mới sẽ là $30\\%%$' % move_ha
        list_da_4 = [da_4_d, da_4_s]
        lg_4 = ('''Diện tích $%s\\text{ ha}$ chiếm $\\dfrac{%s}{%s} \\cdot 100\\%% = 4\\%%$ tổng diện tích đất canh tác. Khi chuyển sang trồng cây ăn quả thì tỉ lệ đất trồng cây ăn quả mới là $28\\%% + 4\\%% = 32\\%%$.''' % (move_ha, move_ha, '{:,}'.format(tot_ha).replace(',', '\\,')))

        while True:
            a1 = random.choice(list_da_1)
            a2 = random.choice(list_da_2)
            a3 = random.choice(list_da_3)
            a4 = random.choice(list_da_4)
            if 1 <= count_true_answers([a1, a2, a3, a4]) <= 3:
                break

        content = ('\\begin{minipage}{\\textwidth} \n'
                   '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
                   '\\choiceTFn \n'
                   '{' + str(a1) + '}\n'
                   '{' + str(a2) + '}\n'
                   '{' + str(a3) + '}\n'
                   '{' + str(a4) + '}\n'
                   '\\loigiai{ \n'
                   '\\begin{enumEX}[a)]{1} \n'
                   '\\item ' + str(lg_1) + '\n'
                   '\\item ' + str(lg_2) + '\n'
                   '\\item ' + str(lg_3) + '\n'
                   '\\item ' + str(lg_4) + '\n'
                   '\\end{enumEX}} \n'
                   '\\end{ex}\n \\end{minipage}\n\n')
        return content
