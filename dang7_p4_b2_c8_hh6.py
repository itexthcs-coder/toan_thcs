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
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang7_p4_b2_c8_hh6(self):
    pts = random.choice([['A', 'B', 'C', 'D', 'O', 'M', 'N'], ['P', 'Q', 'R', 'S', 'I', 'E', 'F']])
    pA, pB, pC, pD, pO, pM, pN = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (A) at (1.3,2.3);\n'
        '\\coordinate (D) at (5.5,2.3);\n'
        '\\coordinate (O) at (2.75,1.15);\n'
        '\\coordinate (M) at (3.48,0.58);\n'
        '\\coordinate (N) at (2.02,1.72);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(C);\n'
        '\\draw[line width=1pt] (B)--(D);\n'
        '\\fill (A) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (O) circle (1pt) node[above=3pt] {$%s$};\n'
        '\\fill (M) circle (1pt) node[below left=1pt] {$%s$};\n'
        '\\fill (N) circle (1pt) node[above right=1pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD, pO, pM, pN)
    noidungcauhoi = (
        'Cho hình bình hành $%s%s%s%s$ có điểm $%s$ vừa nằm giữa $%s$ và $%s$, vừa nằm giữa $%s$ và $%s$ (như hình vẽ). '
        'Lấy điểm $%s$ nằm giữa $%s$ và $%s$, lấy điểm $%s$ nằm trên tia đối của tia $%s%s$ sao cho $%s$ nằm giữa $%s$ và $%s$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh hai tia $%s%s$ và $%s%s$ trùng nhau, đồng thời giải thích vì sao điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Kể tên các tia đối của tia $%s%s$ có trên đường thẳng $%s%s$ (viết theo hai điểm đã có trên hình) và giải thích vì sao ba điểm $%s, %s, %s$ không thẳng hàng.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pO, pA, pC, pB, pD, pM, pO, pC, pN, pO, pC, pN, pO, pA, tikz, pO, pM, pO, pC, pO, pM, pN, pO, pC, pA, pC, pM, pB, pD)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm giữa hai điểm $%s$ và $%s$ nên $%s$ thuộc tia $%s%s$ ($%s \\ne %s$). Do đó hai tia $%s%s$ và $%s%s$ trùng nhau.\\\\\n'
        'Vì $%s$ nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$, do $%s$ nằm giữa $%s$ và $%s$) mà tia $%s%s$ trùng với tia $%s%s$, nên $%s$ cũng nằm trên tia đối của tia $%s%s$.\\\\\n'
        'Vậy điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Tia đối của tia $%s%s$ là tia gốc $%s$ hướng về phía $%s$, tức là tia $%s%s$ hoặc tia $%s%s$.\\\\\n'
        'Hai đường thẳng $%s%s$ và $%s%s$ cắt nhau tại $%s$ nên chỉ có $%s$ là điểm chung duy nhất. Vì $%s$ thuộc đường thẳng $%s%s$ và $%s \\ne %s$ nên $%s$ không nằm trên đường thẳng $%s%s$. Do đó ba điểm $%s, %s, %s$ không thẳng hàng.\n'
        '\\end{enumEX}'
    ) % (pM, pO, pC, pM, pO, pC, pM, pO, pO, pM, pO, pC, pN, pO, pC, pN, pO, pN, pO, pA, pO, pC, pO, pM, pN, pO, pM, pO, pM, pN, pO, pC, pO, pA, pO, pA, pO, pN, pA, pC, pB, pD, pO, pO, pM, pA, pC, pM, pO, pM, pB, pD, pM, pB, pD)
    return _p4_wrap(noidungcauhoi, loigiai)
