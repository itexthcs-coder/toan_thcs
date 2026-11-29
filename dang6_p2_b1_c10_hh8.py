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


def bt_dang6_p2_b1_c10_hh8(self):
    # Dạng 6: Bài toán ngược tìm cạnh đáy và diện tích mặt bên từ diện tích xung quanh
    a = random.choice([4, 6, 8, 10, 12])
    d = random.choice([5, 7, 9, 11])
    chu_vi = 3 * a
    p = chu_vi // 2
    s_xq = p * d
    s_mb = s_xq // 3

    noidungcauhoi = ('''Một hình chóp tam giác đều $S.ABC$ có diện tích xung quanh bằng $%s\\text{ cm}^2$ và độ dài trung đoạn $SM = %s\\text{ cm}$.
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
\\end{center}''' % (s_xq, d))

    da1_d = '\\True Nửa chu vi đáy của hình chóp bằng $%s\\text{ cm}$' % (p)
    da1_s = 'Nửa chu vi đáy của hình chóp bằng $%s\\text{ cm}$' % (chu_vi)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Từ công thức $S_{xq} = p \\cdot d$, ta suy ra nửa chu vi đáy là $p = \\dfrac{S_{xq}}{d} = \\dfrac{%s}{%s} = %s\\text{ cm}$.''' % (s_xq, d, p))

    da2_d = '\\True Chu vi đáy của hình chóp bằng $%s\\text{ cm}$' % (chu_vi)
    da2_s = 'Chu vi đáy của hình chóp bằng $%s\\text{ cm}$' % (p)
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Chu vi đáy của hình chóp là $C = 2p = 2 \\cdot %s = %s\\text{ cm}$.''' % (p, chu_vi))

    da3_d = '\\True Độ dài mỗi cạnh đáy của hình chóp bằng $%s\\text{ cm}$' % (a)
    da3_s = 'Độ dài mỗi cạnh đáy của hình chóp bằng $%s\\text{ cm}$' % (a * 2)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Vì đáy là tam giác đều có $3$ cạnh bằng nhau nên độ dài mỗi cạnh đáy là $a = \\dfrac{C}{3} = \\dfrac{%s}{3} = %s\\text{ cm}$.''' % (chu_vi, a))

    da4_d = '\\True Diện tích một mặt bên của hình chóp bằng $%s\\text{ cm}^2$' % (s_mb)
    da4_s = 'Diện tích một mặt bên của hình chóp bằng $%s\\text{ cm}^2$' % (s_xq)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Vì $3$ mặt bên là các tam giác cân bằng nhau nên diện tích mỗi mặt bên là $\\dfrac{S_{xq}}{3} = \\dfrac{%s}{3} = %s\\text{ cm}^2$.''' % (s_xq, s_mb))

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
