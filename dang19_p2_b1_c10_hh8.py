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


def bt_dang19_p2_b1_c10_hh8(self):
    # Dạng 19 (Thực tế): Mái che giếng trời hình chóp tam giác đều lợp kính cường lực
    bo_ba = random.choice([
        (Decimal('1.0'), Decimal('2.4'), Decimal('2.6')),
        (Decimal('1.2'), Decimal('1.6'), Decimal('2.0')),
        (Decimal('1.5'), Decimal('2.0'), Decimal('2.5')),
        (Decimal('0.6'), Decimal('0.8'), Decimal('1.0'))
    ])
    nua_a, d, canh_ben = bo_ba
    a = nua_a * Decimal('2')
    s_1_mat = (a * d) / Decimal('2')
    s_xq = s_1_mat * Decimal('3')
    don_gia = random.choice([600000, 650000, 700000])
    nhan_cong = random.choice([1000000, 1200000, 1500000])
    tong_tien = int(s_xq * Decimal(str(don_gia))) + nhan_cong

    a_str = str(a.normalize()).replace('.', ',')
    nua_a_str = str(nua_a.normalize()).replace('.', ',')
    d_str = str(d.normalize()).replace('.', ',')
    cb_str = str(canh_ben.normalize()).replace('.', ',')
    s_1_str = str(s_1_mat.normalize()).replace('.', ',')
    s_xq_str = str(s_xq.normalize()).replace('.', ',')

    noidungcauhoi = ('''Một kiến trúc sư thiết kế mái che lấy sáng cho giếng trời có dạng hình chóp tam giác đều $S.ABC$ khung thép, lợp kính cường lực ở $3$ mặt bên (mặt đáy để trống thông gió). Biết cạnh đáy của khung giếng trời dài $%s\\text{ m}$ và cạnh bên của mái chóp dài $%s\\text{ m}$.
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Hạng mục dự toán} & \\textbf{Đơn giá / Thông số} \\\\
\\hline
Cạnh đáy mái chóp ($BC$) & $%s\\text{ m}$ \\\\
\\hline
Cạnh bên mái chóp ($SB$) & $%s\\text{ m}$ \\\\
\\hline
Đơn giá kính cường lực & $%s\\text{ đồng/m}^2$ \\\\
\\hline
Chi phí nhân công lắp đặt & $%s\\text{ đồng}$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2,-1.5);
\\coordinate (C) at (5,0);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (N) at ($(A)!0.5!(C)$);
\\coordinate (O) at (intersection of A--M and B--N);
\\coordinate (S) at ($(O)+(0,4.2)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(M);
\\draw[line width=1pt, dashed] (A)--(C) (A)--(M) (B)--(N) (S)--(O) (O)--(M);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (O) circle (1pt) node[below left] {$O$};
\\fill (M) circle (1pt) node[below right] {$M$};
\\end{tikzpicture}
\\end{center}''' % (a_str, cb_str, a_str, cb_str, don_gia, nhan_cong))

    da1_d = '\\True Độ dài trung đoạn $SM$ của mỗi tấm kính mặt bên bằng $%s\\text{ m}$' % (d_str)
    da1_s = 'Độ dài trung đoạn $SM$ của mỗi tấm kính mặt bên bằng $%s\\text{ m}$' % (cb_str)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Nửa cạnh đáy là $BM = \\dfrac{%s}{2} = %s\\text{ m}$. Áp dụng định lí Pythagore trong tam giác vuông $SMB$, trung đoạn $SM = \\sqrt{%s^2 - %s^2} = %s\\text{ m}$.''' % (a_str, nua_a_str, cb_str, nua_a_str, d_str))

    da2_d = '\\True Diện tích một tấm kính mặt bên là $%s\\text{ m}^2$' % (s_1_str)
    da2_s = 'Diện tích một tấm kính mặt bên là $%s\\text{ m}^2$' % (str((a * d).normalize()).replace('.', ','))
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Diện tích một mặt bên là $\\dfrac{1}{2} \\cdot BC \\cdot SM = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ m}^2$.''' % (a_str, d_str, s_1_str))

    da3_d = '\\True Tổng diện tích kính cường lực cần dùng để lợp kín $3$ mặt bên của mái che là $%s\\text{ m}^2$' % (s_xq_str)
    da3_s = 'Tổng diện tích kính cường lực cần dùng để lợp kín $3$ mặt bên của mái che là $%s\\text{ m}^2$' % (str((s_1_mat * Decimal('4')).normalize()).replace('.', ','))
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Tổng diện tích kính cường lực lợp $3$ mặt bên là $S_{xq} = 3 \\cdot %s = %s\\text{ m}^2$.''' % (s_1_str, s_xq_str))

    da4_d = '\\True Tổng chi phí hoàn thiện phần kính (bao gồm vật liệu và nhân công) là $%s\\text{ đồng}$' % (tong_tien)
    da4_s = 'Tổng chi phí hoàn thiện phần kính (bao gồm vật liệu và nhân công) là $%s\\text{ đồng}$' % (tong_tien - nhan_cong)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Tiền mua kính là $%s \\cdot %s = %s\\text{ đồng}$. Cộng thêm tiền nhân công $%s\\text{ đồng}$, tổng chi phí là $%s\\text{ đồng}$.''' % (s_xq_str, don_gia, int(s_xq * Decimal(str(don_gia))), nhan_cong, tong_tien))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        da_1 = random.choice([da1_d, da1_s])
        da_2 = random.choice([da2_d, da2_s])
        da_3 = random.choice([da3_d, da3_s])
        da_4 = random.choice([da4_d, da4_s])
        answers = [da_1, da_2, da_3, da_4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    list_1 = [da_1, da_2, da_3, da_4]
    list_2 = [lg_1, lg_2, lg_3, lg_4]
    combined = list(zip(list_1, list_2))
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
