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


def bt_dang20_p2_b1_c10_hh8(self):
    # Dạng 20 (Thực tế): Khối pha lê trưng bày hình chóp tam giác đều -> Thể tích, khối lượng, mực nước dâng
    a = random.choice([20, 30, 40])
    h = random.choice([30, 45, 60])
    s_day_he_so = (a ** 2) // 4
    v_he_so = (s_day_he_so * h) // 3
    can3 = Decimal('1.732')
    v_dec = (Decimal(str(v_he_so)) * can3).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    kl_gram = v_dec * Decimal('2.5')
    kl_kg = (kl_gram / Decimal('1000')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    kl_kg_sai = (kl_kg + Decimal('3.5')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    
    s_be = 1000
    h_dang = (v_dec / Decimal(str(s_be))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    h_dang_sai = (h_dang * Decimal('2')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    v_str = str(v_dec).replace('.', ',')
    kl_kg_str = str(kl_kg).replace('.', ',')
    kl_kg_sai_str = str(kl_kg_sai).replace('.', ',')
    h_dang_str = str(h_dang).replace('.', ',')
    h_dang_sai_str = str(h_dang_sai).replace('.', ',')

    noidungcauhoi = ('''Tại một bảo tàng địa chất, người ta đặt một khối pha lê đặc trong suốt dạng hình chóp tam giác đều $S.ABC$ để trưng bày, có cạnh đáy bằng $%s\\text{ cm}$ và chiều cao $SO = %s\\text{ cm}$. Biết khối lượng riêng của loại pha lê này là $2,5\\text{ g/cm}^3$ và lấy $\\sqrt{3} \\approx 1,732$.
\\begin{center}
\\begin{tabular}{|l|c|}
\\hline
\\textbf{Thông số mẫu vật} & \\textbf{Giá trị} \\\\
\\hline
Cạnh đáy khối pha lê ($BC$) & $%s\\text{ cm}$ \\\\
\\hline
Chiều cao khối pha lê ($SO$) & $%s\\text{ cm}$ \\\\
\\hline
Khối lượng riêng pha lê & $2,5\\text{ g/cm}^3$ \\\\
\\hline
Diện tích đáy bể thử nghiệm & $1\\,000\\text{ cm}^2$ \\\\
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

    da1_d = '\\True Diện tích mặt đáy của khối pha lê bằng $%s\\sqrt{3}\\text{ cm}^2$' % (s_day_he_so)
    da1_s = 'Diện tích mặt đáy của khối pha lê bằng $%s\\sqrt{3}\\text{ cm}^2$' % (s_day_he_so * 2)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Diện tích mặt đáy tam giác đều cạnh $%s\\text{ cm}$ là $S_{\\text{đáy}} = \\dfrac{%s^2\\sqrt{3}}{4} = %s\\sqrt{3}\\text{ cm}^2$.''' % (a, a, s_day_he_so))

    da2_d = '\\True Thể tích của khối pha lê xấp xỉ $%s\\text{ cm}^3$' % (v_str)
    da2_s = 'Thể tích của khối pha lê xấp xỉ $%s\\text{ cm}^3$' % (str((v_dec * Decimal('3')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ','))
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Thể tích khối pha lê là $V = \\dfrac{1}{3} S_{\\text{đáy}} \\cdot h = \\dfrac{1}{3} \\cdot %s\\sqrt{3} \\cdot %s = %s\\sqrt{3} \\approx %s\\text{ cm}^3$.''' % (s_day_he_so, h, v_he_so, v_str))

    da3_d = '\\True Khối lượng của khối pha lê này xấp xỉ $%s\\text{ kg}$' % (kl_kg_str)
    da3_s = 'Khối lượng của khối pha lê này nặng tới $%s\\text{ kg}$' % (kl_kg_sai_str)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Khối lượng khối pha lê là $m = V \\cdot D \\approx %s \\cdot 2,5 = %s\\text{ g} \\approx %s\\text{ kg}$.''' % (v_str, str(kl_gram.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ','), kl_kg_str))

    da4_d = '\\True Khi thả chìm hoàn toàn khối pha lê vào bể nước hình hộp chữ nhật có diện tích đáy $1\\,000\\text{ cm}^2$ (nước không tràn), mực nước dâng thêm xấp xỉ $%s\\text{ cm}$' % (h_dang_str)
    da4_s = 'Khi thả chìm hoàn toàn khối pha lê vào bể nước hình hộp chữ nhật có diện tích đáy $1\\,000\\text{ cm}^2$ (nước không tràn), mực nước dâng thêm xấp xỉ $%s\\text{ cm}$' % (h_dang_sai_str)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Thể tích phần nước dâng lên bằng thể tích khối pha lê chiếm chỗ, nên chiều cao mực nước dâng thêm là $\\Delta h = \\dfrac{V}{S_{\\text{bể}}} \\approx \\dfrac{%s}{1\\,000} \\approx %s\\text{ cm}$.''' % (v_str, h_dang_str))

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
