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


def bt_dang14_p2_b1_c10_hh8(self):
    # Dạng 14: Ghép khít mặt đáy của hai hình chóp tam giác đều giống hệt nhau
    a = random.choice([6, 12])
    h = random.choice([4, 5, 7, 8])
    am_he_so = a // 2
    om_he_so = a // 6
    d_trong_can = h**2 + 3 * (om_he_so ** 2)
    s_day_he_so = (a ** 2) // 4
    v_moi_he_so = (2 * s_day_he_so * h) // 3

    noidungcauhoi = ('''Ghép khít mặt đáy $ABC$ của hai hình chóp tam giác đều $S.ABC$ và $K.ABC$ giống hệt nhau (mỗi hình có cạnh đáy bằng $%s\\text{ cm}$ và chiều cao bằng $%s\\text{ cm}$) để tạo thành một khối đa diện $6$ mặt (lưỡng chóp tam giác).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2,-1.1);
\\coordinate (C) at (4.8,0);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (N) at ($(A)!0.5!(C)$);
\\coordinate (O) at (intersection of A--M and B--N);
\\coordinate (S1) at ($(O)+(0,2.8)$);
\\coordinate (S2) at ($(O)+(0,-2.8)$);
\\draw[line width=1pt] (S1)--(A) (S1)--(B) (S1)--(C) (S2)--(A) (S2)--(B) (S2)--(C) (A)--(B)--(C);
\\draw[line width=1pt, dashed] (A)--(C) (S1)--(S2);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (O) circle (1pt) node[right] {$O$};
\\fill (S1) circle (1pt) node[above] {$S$};
\\fill (S2) circle (1pt) node[below] {$K$};
\\end{tikzpicture}
\\end{center}''' % (a, h))

    da1_d = '\\True Khối đa diện mới tạo thành có $6$ mặt ngoài đều là các tam giác cân bằng nhau'
    da1_s = 'Khối đa diện mới tạo thành có $6$ mặt ngoài đều là các tam giác vuông'
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Khi ghép khít hai mặt đáy lại với nhau, phần bề mặt bên ngoài gồm $3$ mặt bên của hình chóp $S.ABC$ và $3$ mặt bên của hình chóp $K.ABC$. Vì hai hình chóp giống hệt nhau nên $6$ mặt này đều là các tam giác cân bằng nhau.''')

    da2_d = '\\True Trung đoạn của mỗi hình chóp thành phần bằng $\\sqrt{%s}\\text{ cm}$' % (d_trong_can)
    da2_s = 'Trung đoạn của mỗi hình chóp thành phần bằng $\\sqrt{%s}\\text{ cm}$' % (h**2 + (a // 2)**2)
    da_2 = random.choice([da2_d, da2_s])
    str_om = '\\sqrt{3}' if om_he_so == 1 else '%s\\sqrt{3}' % om_he_so
    lg_2 = ('''Đường cao tam giác đáy là $%s\\sqrt{3}\\text{ cm}$, suy ra khoảng cách từ tâm đáy đến cạnh đáy là $OM = %s\\text{ cm}$. Trung đoạn mỗi hình chóp là $d = \\sqrt{h^2 + OM^2} = \\sqrt{%s^2 + (%s)^2} = \\sqrt{%s}\\text{ cm}$.''' % (am_he_so, str_om, h, str_om, d_trong_can))

    da3_d = '\\True Diện tích toàn phần của khối đa diện mới bằng tổng diện tích xung quanh của hai hình chóp ban đầu'
    da3_s = 'Diện tích toàn phần của khối đa diện mới bằng tổng diện tích toàn phần của hai hình chóp ban đầu'
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Vì hai mặt đáy $ABC$ đã được ghép khít vào bên trong khối đa diện nên diện tích bề mặt bên ngoài chỉ còn lại tổng diện tích của $6$ mặt bên, tức là bằng tổng diện tích xung quanh của hai hình chóp ban đầu.''')

    da4_d = '\\True Thể tích của khối đa diện mới bằng $%s\\sqrt{3}\\text{ cm}^3$' % (v_moi_he_so)
    da4_s = 'Thể tích của khối đa diện mới bằng $%s\\sqrt{3}\\text{ cm}^3$' % (v_moi_he_so // 2)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Diện tích mặt đáy $ABC$ là $S_{\\text{đáy}} = %s\\sqrt{3}\\text{ cm}^2$. Thể tích khối đa diện mới gấp đôi thể tích mỗi hình chóp: $V = 2 \\cdot \\left(\\dfrac{1}{3} \\cdot %s\\sqrt{3} \\cdot %s\\right) = %s\\sqrt{3}\\text{ cm}^3$.''' % (s_day_he_so, s_day_he_so, h, v_moi_he_so))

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
