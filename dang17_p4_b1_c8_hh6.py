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

def bt_dang17_p4_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'K', 'M', 'N', 'P'], 6)
    pA, pB, pC, pM, pN, pK = pts
    d = random.choice(['d', 'a', 'm'])
    tikz1 = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.6,2.8);\n'
        '\\coordinate (B) at (2.8,2.0);\n'
        '\\coordinate (C) at (4.6,2.8);\n'
        '\\coordinate (M) at (4.6,0.8);\n'
        '\\coordinate (N) at (2.0,0.8);\n'
        '\\draw[line width=1pt] (0.3,0.8)--(5.8,0.8) node[right] {$%s$};\n'
        '\\draw[line width=1pt, dashed] (1.0,3.2)--(5.2,0.4);\n'
        '\\draw[line width=1pt, dotted] (1.0,2.8)--(5.4,2.8);\n'
        '\\fill (A) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (M) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (N) circle (1.2pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (d, pA, pB, pC, pM, pN)
    tikz2 = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (1.6,2.8);\n'
        '\\coordinate (B) at (2.8,2.0);\n'
        '\\coordinate (C) at (4.6,2.8);\n'
        '\\coordinate (M) at (4.6,0.8);\n'
        '\\coordinate (N) at (2.0,0.8);\n'
        '\\draw[line width=1pt] (0.3,0.8)--(5.8,0.8) node[right] {$%s$};\n'
        '\\draw[line width=1pt, dashed] (1.0,3.2)--(5.2,0.4);\n'
        '\\draw[line width=1pt] (1.6,0.2)--(3.2,2.6);\n'
        '\\fill (A) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (B) circle (1.2pt) node[above right] {$%s$};\n'
        '\\fill (C) circle (1.2pt) node[above] {$%s$};\n'
        '\\fill (M) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (N) circle (1.2pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (d, pA, pB, pC, pM, pN)
    noidungcauhoi = (
        'Trong một buổi thực hành đo đạc ngoài thực địa (hình vẽ), bên kia bãi cỏ có ba cột mốc $%s, %s, %s$ (không nằm trên mép đường thẳng $%s$) sao cho đường thẳng $%s%s$ song song với mép đường $%s$, còn đường thẳng $%s%s$ cắt mép đường $%s$ tại $%s$. Trên mép đường $%s$ đã đóng sẵn một cọc mốc $%s$ khác $%s$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao một bạn học sinh đứng ngắm sao cho hai cột mốc $%s, %s$ và cọc trên mép đường $%s$ thẳng hàng thì chỉ tìm được duy nhất một vị trí là điểm $%s$.\n'
        '\\item Một bạn khác muốn tìm điểm $%s$ trên mép đường $%s$ sao cho $%s, %s, %s$ thẳng hàng; hỏi bạn đó có tìm được không? Vì sao? Sau đó vẽ đường thẳng $%s%s$ và nêu giao điểm của nó với đường thẳng $%s$ và với đường thẳng $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, d, pA, pC, d, pA, pB, d, pM, d, pN, pM, tikz1, pA, pB, d, pM, pK, d, pA, pC, pK, pB, pN, d, pA, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Điểm cần tìm trên mép đường $%s$ để thẳng hàng với $%s, %s$ phải nằm trên cả hai đường thẳng $%s%s$ và $%s$.\\\\\n'
        'Vì $%s, %s \\notin %s$ nên hai đường thẳng $%s%s$ và $%s$ phân biệt, chúng cắt nhau tại điểm chung duy nhất là $%s$. Do đó chỉ có duy nhất một vị trí thỏa mãn là điểm $%s$.\n'
        '\\item Không thể tìm được điểm $%s \\in %s$ sao cho $%s, %s, %s$ thẳng hàng. Vì nếu có điểm $%s$ như vậy thì $%s$ là điểm chung của hai đường thẳng $%s%s$ và $%s$, vô lí vì $%s%s // %s$.\\\\\n'
        'Vẽ đường thẳng $%s%s$ như hình bên dưới:\\\\\n%s\n'
        '- Đường thẳng $%s%s$ cắt đường thẳng $%s$ tại điểm chung duy nhất là $%s$.\\\\\n'
        '- Đường thẳng $%s%s$ cắt đường thẳng $%s%s$ tại điểm chung duy nhất là $%s$.\n'
        '\\end{enumEX}'
    ) % (d, pA, pB, pA, pB, d, pA, pB, d, pA, pB, d, pM, pM, pK, d, pA, pC, pK, pK, pK, pA, pC, d, pA, pC, d, pB, pN, tikz2, pB, pN, d, pN, pB, pN, pA, pB, pB)
    return _p4_wrap(noidungcauhoi, loigiai)
