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


def bt_dang18_p2_b1_c10_hh8(self):
    # Dạng 18 (Thực tế): Khuôn làm bánh hình chóp tam giác đều
    a = random.choice([10, 12, 14])
    h = random.choice([9, 12, 15])
    can3 = Decimal('1.732')
    s_day_dec = (Decimal(str(a**2)) * can3 / Decimal('4')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    v_banh_dec = (s_day_dec * Decimal(str(h)) / Decimal('3')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    
    nguyen_lieu = 2000
    so_banh_toi_da = int(Decimal(str(nguyen_lieu)) // v_banh_dec)
    so_banh_sai = so_banh_toi_da + 2
    h_nua = Decimal(str(h)) / Decimal('2')
    h_nua_str = str(h_nua.normalize()).replace('.', ',')

    s_day_str = str(s_day_dec).replace('.', ',')
    v_banh_str = str(v_banh_dec).replace('.', ',')

    noidungcauhoi = ('''Bác Lan thiết kế một chiếc khuôn làm bánh bằng gỗ có lòng khuôn dạng hình chóp tam giác đều $S.ABC$ với cạnh đáy bằng $%s\\text{ cm}$ và chiều cao lòng khuôn $SO = %s\\text{ cm}$. Lấy $\\sqrt{3} \\approx 1,732$.
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Đặc điểm khuôn bánh} & \\textbf{Kích thước} \\\\
\\hline
Cạnh miệng khuôn ($BC$) & $%s\\text{ cm}$ \\\\
\\hline
Chiều cao lòng khuôn ($SO$) & $%s\\text{ cm}$ \\\\
\\hline
Tổng lượng nguyên liệu chuẩn bị & $2\\text{ lít}$ ($2\\,000\\text{ cm}^3$) \\\\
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
\\end{center}''' % (a, h, a, h))

    da1_d = '\\True Diện tích miệng khuôn (mặt đáy tam giác đều) xấp xỉ $%s\\text{ cm}^2$' % (s_day_str)
    da1_s = 'Diện tích miệng khuôn (mặt đáy tam giác đều) xấp xỉ $%s\\text{ cm}^2$' % (str((s_day_dec * 2).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ','))
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Diện tích miệng khuôn tam giác đều cạnh $%s\\text{ cm}$ là $S_{\\text{đáy}} = \\dfrac{%s^2\\sqrt{3}}{4} \\approx \\dfrac{%s \\cdot 1,732}{4} = %s\\text{ cm}^2$.''' % (a, a, a**2, s_day_str))

    da2_d = '\\True Thể tích của mỗi chiếc bánh khi đổ đầy khuôn xấp xỉ $%s\\text{ cm}^3$' % (v_banh_str)
    da2_s = 'Thể tích của mỗi chiếc bánh khi đổ đầy khuôn xấp xỉ $%s\\text{ cm}^3$' % (str((v_banh_dec * 3).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ','))
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Thể tích mỗi chiếc bánh là $V = \\dfrac{1}{3} S_{\\text{đáy}} \\cdot h \\approx \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ cm}^3$.''' % (s_day_str, h, v_banh_str))

    da3_d = '\\True Với $2\\text{ lít}$ ($2\\,000\\text{ cm}^3$) nguyên liệu đã trộn đều, bác Lan có thể đổ được tối đa $%s$ chiếc bánh đầy khuôn' % (so_banh_toi_da)
    da3_s = 'Với $2\\text{ lít}$ ($2\\,000\\text{ cm}^3$) nguyên liệu đã trộn đều, bác Lan có thể đổ được tối đa $%s$ chiếc bánh đầy khuôn' % (so_banh_sai)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Ta có $\\dfrac{2\\,000}{%s} \\approx %s$. Do đó bác Lan đổ được tối đa $%s$ chiếc bánh đầy khuôn.''' % (v_banh_str, str((Decimal('2000') / v_banh_dec).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ','), so_banh_toi_da))

    da4_d = '\\True Để giảm lượng nguyên liệu mỗi chiếc bánh đi một nửa mà vẫn giữ nguyên kích thước miệng khuôn, chiều cao lòng khuôn mới phải là $%s\\text{ cm}$' % (h_nua_str)
    da4_s = 'Để giảm lượng nguyên liệu mỗi chiếc bánh đi một nửa mà vẫn giữ nguyên kích thước miệng khuôn, chiều cao lòng khuôn mới phải là $%s\\text{ cm}$' % (h)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Vì $V = \\dfrac{1}{3} S_{\\text{đáy}} \\cdot h$ tỉ lệ thuận với $h$ khi $S_{\\text{đáy}}$ không đổi nên để thể tích bánh giảm đi một nửa thì chiều cao lòng khuôn mới là $h_{1} = \\dfrac{%s}{2} = %s\\text{ cm}$.''' % (h, h_nua_str))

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
