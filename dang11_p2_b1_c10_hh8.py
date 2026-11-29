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


def bt_dang11_p2_b1_c10_hh8(self):
    # Dạng 11: Cho cạnh đáy và S_xq -> tìm trung đoạn, cạnh bên, OM và chiều cao SO
    k = random.choice([1, 2])
    a = 6 * k
    nua_a = 3 * k
    d = 5 * k
    p = (3 * a) // 2
    s_xq = p * d
    sb_trong_can = d**2 + nua_a**2
    om_he_so = k
    so_trong_can = d**2 - 3 * (om_he_so ** 2)

    noidungcauhoi = ('''Một hình chóp tam giác đều $S.ABC$ có cạnh đáy $BC = %s\\text{ cm}$ và diện tích xung quanh bằng $%s\\text{ cm}^2$. Gọi $O$ là trọng tâm đáy, $M$ là trung điểm của $BC$.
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
\\end{center}''' % (a, s_xq))

    da1_d = '\\True Trung đoạn $SM$ của hình chóp bằng $%s\\text{ cm}$' % (d)
    da1_s = 'Trung đoạn $SM$ của hình chóp bằng $%s\\text{ cm}$' % (2 * d)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Nửa chu vi đáy là $p = \\dfrac{3 \\cdot %s}{2} = %s\\text{ cm}$. Trung đoạn của hình chóp là $d = SM = \\dfrac{S_{xq}}{p} = \\dfrac{%s}{%s} = %s\\text{ cm}$.''' % (a, p, s_xq, p, d))

    da2_d = '\\True Cạnh bên $SB$ của hình chóp bằng $\\sqrt{%s}\\text{ cm}$' % (sb_trong_can)
    da2_s = 'Cạnh bên $SB$ của hình chóp bằng $\\sqrt{%s}\\text{ cm}$' % (d**2 - nua_a**2)
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Tam giác $SMB$ vuông tại $M$ có $BM = %s\\text{ cm}$ và $SM = %s\\text{ cm}$, suy ra $SB = \\sqrt{SM^2 + BM^2} = \\sqrt{%s^2 + %s^2} = \\sqrt{%s}\\text{ cm}$.''' % (nua_a, d, d, nua_a, sb_trong_can))

    str_om = '\\sqrt{3}' if om_he_so == 1 else '%s\\sqrt{3}' % om_he_so
    str_om_sai = '2\\sqrt{3}' if om_he_so == 1 else '%s\\sqrt{3}' % (2 * om_he_so)

    da3_d = '\\True Khoảng cách $OM$ từ trọng tâm đáy đến trung điểm cạnh đáy bằng $%s\\text{ cm}$' % (str_om)
    da3_s = 'Khoảng cách $OM$ từ trọng tâm đáy đến trung điểm cạnh đáy bằng $%s\\text{ cm}$' % (str_om_sai)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Đường cao tam giác đều đáy là $AM = \\dfrac{%s\\sqrt{3}}{2} = %s\\sqrt{3}\\text{ cm}$. Do đó $OM = \\dfrac{1}{3}AM = %s\\text{ cm}$.''' % (a, 3 * k, str_om))

    da4_d = '\\True Chiều cao $SO$ của hình chóp bằng $\\sqrt{%s}\\text{ cm}$' % (so_trong_can)
    da4_s = 'Chiều cao $SO$ của hình chóp bằng $%s\\text{ cm}$' % (d - k)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Tam giác $SOM$ vuông tại $O$ nên $SO = \\sqrt{SM^2 - OM^2} = \\sqrt{%s^2 - (%s)^2} = \\sqrt{%s - %s} = \\sqrt{%s}\\text{ cm}$.''' % (d, str_om, d**2, 3 * (om_he_so**2), so_trong_can))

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
