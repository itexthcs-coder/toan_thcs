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


def bt_dang15_p2_b1_c10_hh8(self):
    # Dạng 15: So sánh thể tích giữa hình lăng trụ đứng tam giác đều và hình chóp tam giác đều
    a = random.choice([4, 6, 8, 10])
    h1 = random.choice([3, 6, 9, 12])
    s_day_he_so = (a ** 2) // 4
    v_lt_he_so = s_day_he_so * h1
    h2_bang = 3 * h1
    h2_sai = h1 // 3

    noidungcauhoi = ('''Một hình lăng trụ đứng $ABC.DEF$ có đáy là tam giác đều cạnh $a = %s\\text{ cm}$, chiều cao $h_1 = %s\\text{ cm}$. Một hình chóp tam giác đều $S.ABC$ có đáy chung là tam giác đều $ABC$ cạnh $a = %s\\text{ cm}$ và chiều cao $h_2$.
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (1.8,-1.2);
\\coordinate (C) at (4.5,0);
\\coordinate (A1) at (0,3.6);
\\coordinate (B1) at (1.8,2.4);
\\coordinate (C1) at (4.5,3.6);
\\coordinate (M) at ($(B1)!0.5!(C1)$);
\\coordinate (N) at ($(A1)!0.5!(C1)$);
\\coordinate (S) at (intersection of A1--M and B1--N);
\\draw[line width=1pt] (A)--(B)--(C) (A1)--(B1)--(C1)--cycle (A)--(A1) (B)--(B1) (C)--(C1) (S)--(A) (S)--(B) (S)--(C);
\\draw[line width=1pt, dashed] (A)--(C);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (A1) circle (1pt) node[left] {$D$};
\\fill (B1) circle (1pt) node[below left] {$E$};
\\fill (C1) circle (1pt) node[right] {$F$};
\\fill (S) circle (1pt) node[above] {$S$};
\\end{tikzpicture}
\\end{center}''' % (a, h1, a))

    da1_d = '\\True Diện tích mặt đáy chung của hai hình là $%s\\sqrt{3}\\text{ cm}^2$' % (s_day_he_so)
    da1_s = 'Diện tích mặt đáy chung của hai hình là $%s\\sqrt{3}\\text{ cm}^2$' % (2 * s_day_he_so)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Đường cao của tam giác đều đáy cạnh $%s\\text{ cm}$ là $%s\\sqrt{3}\\text{ cm}$, nên diện tích đáy là $S = \\dfrac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\sqrt{3}\\text{ cm}^2$.''' % (a, a // 2, a, a // 2, s_day_he_so))

    da2_d = '\\True Thể tích của hình lăng trụ đứng bằng $%s\\sqrt{3}\\text{ cm}^3$' % (v_lt_he_so)
    da2_s = 'Thể tích của hình lăng trụ đứng bằng $%s\\sqrt{3}\\text{ cm}^3$' % (v_lt_he_so // 3)
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Thể tích hình lăng trụ đứng là $V_{\\text{lăng trụ}} = S \\cdot h_1 = %s\\sqrt{3} \\cdot %s = %s\\sqrt{3}\\text{ cm}^3$.''' % (s_day_he_so, h1, v_lt_he_so))

    da3_d = '\\True Nếu $h_2 = %s\\text{ cm}$ thì thể tích hình chóp bằng $\\dfrac{1}{3}$ thể tích hình lăng trụ' % (h1)
    da3_s = 'Nếu $h_2 = %s\\text{ cm}$ thì thể tích hình chóp bằng thể tích hình lăng trụ' % (h1)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Khi hai hình có cùng diện tích đáy $S$ và cùng chiều cao ($h_2 = h_1 = %s\\text{ cm}$) thì $V_{\\text{chóp}} = \\dfrac{1}{3} S \\cdot h_1 = \\dfrac{1}{3} V_{\\text{lăng trụ}}$.''' % (h1))

    da4_d = '\\True Để thể tích hình chóp bằng thể tích hình lăng trụ thì chiều cao $h_2$ phải bằng $%s\\text{ cm}$' % (h2_bang)
    da4_s = 'Để thể tích hình chóp bằng thể tích hình lăng trụ thì chiều cao $h_2$ phải bằng $%s\\text{ cm}$' % (h2_sai)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Để $V_{\\text{chóp}} = V_{\\text{lăng trụ}} \\Leftrightarrow \\dfrac{1}{3} S \\cdot h_2 = S \\cdot h_1 \\Leftrightarrow h_2 = 3h_1 = 3 \\cdot %s = %s\\text{ cm}$.''' % (h1, h2_bang))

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
