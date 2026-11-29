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


def bt_dang12_p2_b1_c10_hh8(self):
    # Dạng 12: Tỉ số thể tích khi cắt hình chóp bởi mặt phẳng song song với đáy qua trung điểm cạnh bên
    s_day = random.choice([24, 48, 72])
    h = random.choice([6, 12, 18])
    h_nho = h // 2
    s_nho = s_day // 4
    v_lon = (s_day * h) // 3
    v_nho = v_lon // 8
    v_cut = v_lon - v_nho

    noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có chiều cao $h = %s\\text{ cm}$ và diện tích đáy $S = %s\\text{ cm}^2$. Người ta cắt hình chóp bởi một mặt phẳng song song với đáy đi qua trung điểm $D, E, F$ của các cạnh bên $SA, SB, SC$, chia hình chóp thành một hình chóp nhỏ $S.DEF$ ở trên và một hình chóp cụt ở dưới.
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2.2,-1.5);
\\coordinate (C) at (5.4,0);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (N) at ($(A)!0.5!(C)$);
\\coordinate (O) at (intersection of A--M and B--N);
\\coordinate (S) at ($(O)+(0,4.5)$);
\\coordinate (A1) at ($(S)!0.5!(A)$);
\\coordinate (B1) at ($(S)!0.5!(B)$);
\\coordinate (C1) at ($(S)!0.5!(C)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (A1)--(B1)--(C1);
\\draw[line width=1pt, dashed] (A)--(C) (A1)--(C1) (S)--(O);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (A1) circle (1pt) node[left] {$D$};
\\fill (B1) circle (1pt) node[below left] {$E$};
\\fill (C1) circle (1pt) node[right] {$F$};
\\end{tikzpicture}
\\end{center}''' % (h, s_day))

    da1_d = '\\True Hình chóp nhỏ $S.DEF$ ở trên là hình chóp tam giác đều có chiều cao bằng $%s\\text{ cm}$' % (h_nho)
    da1_s = 'Hình chóp nhỏ $S.DEF$ ở trên là hình chóp tam giác đều có chiều cao bằng $%s\\text{ cm}$' % (h)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Mặt phẳng cắt song song với đáy và đi qua trung điểm các cạnh bên nên hình chóp nhỏ $S.DEF$ là hình chóp tam giác đều có chiều cao $h_{1} = \\dfrac{h}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$.''' % (h, h_nho))

    da2_d = '\\True Cạnh đáy của hình chóp nhỏ bằng một nửa cạnh đáy của hình chóp ban đầu'
    da2_s = 'Cạnh đáy của hình chóp nhỏ bằng một phần tư cạnh đáy của hình chóp ban đầu'
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Trong mỗi mặt bên, $DE, EF, FD$ là các đường trung bình của tam giác nên $DE = \\dfrac{1}{2}AB$, $EF = \\dfrac{1}{2}BC$, $FD = \\dfrac{1}{2}CA$.''')

    da3_d = '\\True Diện tích đáy của hình chóp nhỏ bằng $%s\\text{ cm}^2$' % (s_nho)
    da3_s = 'Diện tích đáy của hình chóp nhỏ bằng $%s\\text{ cm}^2$' % (s_day // 2)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Vì cạnh đáy giảm đi $2$ lần nên diện tích tam giác đều đáy giảm đi $2^2 = 4$ lần: $S_{1} = \\dfrac{S}{4} = \\dfrac{%s}{4} = %s\\text{ cm}^2$.''' % (s_day, s_nho))

    da4_d = '\\True Thể tích phần hình chóp cụt ở dưới bằng $%s\\text{ cm}^3$ (chiếm $\\dfrac{7}{8}$ thể tích hình chóp ban đầu)' % (v_cut)
    da4_s = 'Thể tích phần hình chóp cụt ở dưới bằng $%s\\text{ cm}^3$ (chiếm $\\dfrac{1}{2}$ thể tích hình chóp ban đầu)' % (v_lon // 2)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Thể tích hình chóp ban đầu là $V = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ cm}^3$. Thể tích hình chóp nhỏ là $V_{1} = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s\\text{ cm}^3 = \\dfrac{1}{8}V$. Vậy thể tích phần hình chóp cụt ở dưới là $V_{\\text{cụt}} = V - V_{1} = %s - %s = %s\\text{ cm}^3 = \\dfrac{7}{8}V$.''' % (s_day, h, v_lon, s_nho, h_nho, v_nho, v_lon, v_nho, v_cut))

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
