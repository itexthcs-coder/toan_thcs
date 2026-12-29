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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang1_p4_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    lines = random.sample(['a', 'b', 'd', 'm', 'n', 'x', 'y'], 3)
    ld, la, lb = lines
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.2,1.0);\n'
        '\\coordinate (B) at (3.0,1.0);\n'
        '\\coordinate (C) at (4.8,1.0);\n'
        '\\coordinate (D) at (2.4,2.8);\n'
        '\\draw[line width=1pt] (0.2,1.0)--(5.8,1.0) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.6,0.1)--(2.9,3.55) node[above right] {$%s$};\n'
        '\\draw[line width=1pt] (3.3,0.1)--(2.1,3.7) node[above left] {$%s$};\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[right=3pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (ld, la, lb, pA, pB, pC, pD)
    noidungcauhoi = (
        'Thực hiện các yêu cầu sau:\\\\\n'
        'Vẽ đường thẳng $%s$ đi qua ba điểm phân biệt $%s, %s, %s$ (theo thứ tự đó), lấy điểm $%s$ không thuộc đường thẳng $%s$. Tiếp tục vẽ đường thẳng $%s$ đi qua hai điểm $%s, %s$ và đường thẳng $%s$ đi qua hai điểm $%s, %s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Dùng kí hiệu để diễn đạt quan hệ giữa các điểm $%s, %s$ với đường thẳng $%s$. Nêu ít nhất ba tên gọi khác của đường thẳng $%s$ dựa vào các điểm trên hình.\n'
        '\\item Xác định giao điểm của hai đường thẳng $%s$ và $%s$. Giải thích vì sao ba điểm $%s, %s, %s$ không thẳng hàng.\n'
        '\\end{enumEX}'
    ) % (ld, pA, pB, pC, pD, ld, la, pA, pD, lb, pB, pD, pB, pD, ld, ld, la, lb, pB, pC, pD)
    loigiai = (
        'Hình vẽ minh họa:\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta có $%s \\in %s$ và $%s \\notin %s$.\\\\\n'
        'Vì ba điểm $%s, %s, %s$ cùng nằm trên đường thẳng $%s$ nên đường thẳng $%s$ còn có thể gọi là: đường thẳng $%s%s$ (hoặc $%s%s$), đường thẳng $%s%s$ (hoặc $%s%s$), đường thẳng $%s%s$ (hoặc $%s%s$).\n'
        '\\item Hai đường thẳng $%s$ và $%s$ có điểm chung duy nhất là điểm $%s$ (vì $%s \\in %s$ và $%s \\notin %s$ nên $%s$ và $%s$ phân biệt), suy ra giao điểm của $%s$ và $%s$ là điểm $%s$.\\\\\n'
        'Hai điểm $%s, %s$ cùng thuộc đường thẳng $%s$, còn $%s \\notin %s$, nên không có đường thẳng nào cùng đi qua cả ba điểm $%s, %s, %s$. Do đó ba điểm $%s, %s, %s$ không thẳng hàng.\n'
        '\\end{enumEX}'
    ) % (tikz, pB, ld, pD, ld, pA, pB, pC, ld, ld, pA, pB, pB, pA, pB, pC, pC, pB, pA, pC, pC, pA, la, lb, pD, pA, la, pA, lb, la, lb, la, lb, pD, pB, pC, ld, pD, ld, pB, pC, pD, pB, pC, pD)
    return _p4_wrap(noidungcauhoi, loigiai)
