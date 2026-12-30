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
def bt_dang1_p4_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 4)
    pA, pB, pC, pD = pts
    pO = random.choice(['O', 'I'])
    ray1, ray2 = random.choice([('x', 'y'), ('m', 'n'), ('a', 'b'), ('u', 'v')])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.0,0);\n'
        '\\coordinate (C) at (2.1,0);\n'
        '\\coordinate (O) at (3.2,0);\n'
        '\\coordinate (B) at (4.3,0);\n'
        '\\coordinate (D) at (5.4,0);\n'
        '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0) {$%s$};\n'
        '\\node[right] at (6.4,0) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pC, pO, pB, pD, ray1, ray2)
    noidungcauhoi = (
        'Thực hiện các yêu cầu sau:\\\\\n'
        'Vẽ hai tia đối nhau $%s%s$ và $%s%s$. Lấy điểm $%s$ thuộc tia $%s%s$ ($%s \\ne %s$) và điểm $%s$ thuộc tia $%s%s$ ($%s \\ne %s$). '
        'Sau đó, lấy điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, đồng thời lấy điểm $%s$ thuộc tia $%s%s$ sao cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hình theo đúng các bước trên và viết tên hai tia khác nhau trùng với tia $%s%s$.\n'
        '\\item Chứng minh hai tia $%s%s$ và $%s%s$ là hai tia đối nhau. Giải thích vì sao hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$.\n'
        '\\end{enumEX}'
    ) % (pO, ray1, pO, ray2, pA, pO, ray1, pA, pO, pB, pO, ray2, pB, pO, pC, pO, pA, pD, pO, ray2, pB, pO, pD, pO, ray2, pC, pA, pC, pO, pA, pD, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ minh họa:\n%s\n'
        'Vì $%s$ và $%s$ đều thuộc tia $%s%s$ (và khác $%s$) nên hai tia khác nhau trùng với tia $%s%s$ là: tia $%s%s$ và tia $%s%s$.\n'
        '\\item Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ trên đường thẳng $%s%s$, nên điểm $%s$ chia đường thẳng $%s%s$ thành hai phần là tia $%s%s$ và tia $%s%s$.\\\\\n'
        'Vậy hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\\\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm trên tia $%s%s$ ($%s \\ne %s$). Mặt khác $%s$ nằm trên tia $%s%s$ là tia đối của tia $%s%s$, suy ra $%s$ nằm trên tia $%s%s$ (do $%s$ nằm giữa $%s$ và $%s$ nên tia $%s%s$ chứa toàn bộ tia $%s%s$).\\\\\n'
        'Vì $%s$ thuộc tia $%s%s$ còn $%s$ thuộc tia đối $%s%s$ nên hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$.\n'
        '\\end{enumEX}'
    ) % (tikz, pB, pD, pO, ray2, pO, pO, ray2, pO, pB, pO, pD, pC, pA, pO, ray1, ray2, pC, ray1, ray2, pC, pA, pC, pO, pC, pA, pC, pO, pC, pO, pA, pA, pC, ray1, pA, pC, pD, pO, ray2, pO, ray1, pD, pC, ray2, pC, pO, pD, pC, ray2, pO, ray2, pA, pC, pA, pD, pC, pO, pA, pD, pC)
    return _p4_wrap(noidungcauhoi, loigiai)
