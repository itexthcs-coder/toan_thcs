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
def bt_dang12_p4_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P', 'Q', 'K'], 5)
    p1, p2, p3, p4, p5 = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (P1) at (0.8,0);\n'
        '\\coordinate (P2) at (2.0,0);\n'
        '\\coordinate (P3) at (3.2,0);\n'
        '\\coordinate (P4) at (4.4,0);\n'
        '\\coordinate (P5) at (5.6,0);\n'
        '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
        '\\fill (P1) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P2) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P3) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P4) circle (1pt) node[below] {$%s$};\n'
        '\\fill (P5) circle (1pt) node[below] {$%s$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (6.4,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (p1, p2, p3, p4, p5)
    noidungcauhoi = (
        'Cho năm điểm phân biệt $%s, %s, %s, %s, %s$ cùng nằm trên đường thẳng $xy$ (biết điểm $%s$ nằm về phía $x$ so với điểm $%s$) thỏa mãn đồng thời các điều kiện sau:\n'
        '\\begin{itemize}\n'
        '\\item Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\n'
        '\\item Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\n'
        '\\end{itemize}\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Suy luận từng bước để xác định thứ tự năm điểm trên đường thẳng $xy$ (từ phía $x$ sang phía $y$) và vẽ hình minh họa.\n'
        '\\item Kể tên các điểm trong năm điểm đã cho vừa thuộc tia $%sy$ vừa thuộc tia $%sx$, và viết tên $2$ tia trùng với tia $%s%s$.\n'
        '\\end{enumEX}'
    ) % (p1, p2, p3, p4, p5, p1, p3, p2, p1, p3, p3, p2, p3, p4, p4, p3, p4, p5, p2, p4, p2, p3)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ta suy luận thứ tự từ trái (phía $x$) sang phải (phía $y$) như sau:\n'
        '\\begin{itemize}\n'
        '\\item Vì $%s$ nằm về phía $x$ so với $%s$ và $%s$ nằm giữa $%s$ và $%s$, nên ba điểm $%s, %s, %s$ xếp theo thứ tự từ $x$ sang $y$ là: $%s, %s, %s$.\n'
        '\\item Vì hai tia $%s%s$ và $%s%s$ là hai tia đối nhau nên $%s$ nằm giữa $%s$ và $%s$; suy ra bốn điểm xếp theo thứ tự từ $x$ sang $y$ là: $%s, %s, %s, %s$.\n'
        '\\item Vì hai tia $%s%s$ và $%s%s$ là hai tia đối nhau nên $%s$ nằm giữa $%s$ và $%s$; suy ra thứ tự cả năm điểm từ phía $x$ sang phía $y$ là: $%s, %s, %s, %s, %s$.\n'
        '\\end{itemize}\n'
        'Hình vẽ minh họa:\n%s\n'
        '\\item Dựa theo thứ tự $%s, %s, %s, %s, %s$ trên đường thẳng $xy$:\\\\\n'
        '- Tia $%sy$ gồm điểm $%s$ và các điểm bên phải $%s$: $\\{%s, %s, %s, %s\\}$.\\\\\n'
        '- Tia $%sx$ gồm điểm $%s$ và các điểm bên trái $%s$: $\\{%s, %s, %s, %s\\}$.\\\\\n'
        'Vậy các điểm vừa thuộc tia $%sy$ vừa thuộc tia $%sx$ là: $%s, %s, %s$.\\\\\n'
        'Vì các điểm $%s, %s, %s$ nằm cùng phía (bên phải) đối với điểm $%s$ nên hai tia khác nhau (theo cách viết) trùng với tia $%s%s$ là: tia $%s%s$ và tia $%s%s$ (hoặc tia $%sy$).\n'
        '\\end{enumEX}'
    ) % (p1, p3, p2, p1, p3, p1, p2, p3, p1, p2, p3, p3, p2, p3, p4, p3, p2, p4, p1, p2, p3, p4, p4, p3, p4, p5, p4, p3, p5, p1, p2, p3, p4, p5, tikz, p1, p2, p3, p4, p5, p2, p2, p2, p2, p3, p4, p5, p4, p4, p4, p1, p2, p3, p4, p2, p4, p2, p3, p4, p3, p4, p5, p2, p2, p3, p2, p4, p2, p5, p2)
    return _p4_wrap(noidungcauhoi, loigiai)
