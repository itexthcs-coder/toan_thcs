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

def bt_dang5_p4_b1_c8_hh6(self):
    lines = random.sample(['a', 'b', 'c', 'm', 'n', 'p', 'x', 'y', 'z'], 3)
    la, lb, lc = lines[0], lines[1], lines[2]
    tikz_all = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,2.2)--(2.2,2.2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0,1.4)--(2.2,1.4) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0,0.6)--(2.2,0.6) node[right] {$%s$};\n'
        '\\node at (1.1,-0.3) {($0$ giao điểm)};\n'
        '\\begin{scope}[xshift=3.4cm]\n'
        '\\draw[line width=1pt] (0,1.4)--(2.2,1.4) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.3,0.4)--(1.9,2.4) node[above right] {$%s$};\n'
        '\\draw[line width=1pt] (0.3,2.4)--(1.9,0.4) node[right] {$%s$};\n'
        '\\fill (1.1,1.4) circle (1.2pt);\n'
        '\\node at (1.1,-0.3) {($1$ giao điểm)};\n'
        '\\end{scope}\n'
        '\\begin{scope}[xshift=6.8cm]\n'
        '\\draw[line width=1pt] (0,1.9)--(2.2,1.9) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0,0.9)--(2.2,0.9) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.6,0.4)--(1.6,2.4) node[above] {$%s$};\n'
        '\\fill (1.35,1.9) circle (1.2pt);\n'
        '\\fill (0.85,0.9) circle (1.2pt);\n'
        '\\node at (1.1,-0.3) {($2$ giao điểm)};\n'
        '\\end{scope}\n'
        '\\begin{scope}[xshift=10.2cm]\n'
        '\\draw[line width=1pt] (0,0.8)--(2.2,0.8) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.2,0.4)--(1.3,2.4) node[above] {$%s$};\n'
        '\\draw[line width=1pt] (0.9,2.4)--(2.0,0.4) node[right] {$%s$};\n'
        '\\fill (0.42,0.8) circle (1.2pt);\n'
        '\\fill (1.78,0.8) circle (1.2pt);\n'
        '\\fill (1.1,2.04) circle (1.2pt);\n'
        '\\node at (1.1,-0.3) {($3$ giao điểm)};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, lc, la, lb, lc, la, lb, lc, la, lb, lc)
    noidungcauhoi = (
        'Xét ba đường thẳng phân biệt $%s, %s, %s$ trong mặt phẳng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy nêu tất cả các số giao điểm có thể tạo thành từ ba đường thẳng phân biệt đó; ở mỗi trường hợp hãy mô tả vị trí tương đối giữa chúng và vẽ hình minh họa.\n'
        '\\item Biết $%s // %s$ và tổng số giao điểm của ba đường thẳng $%s, %s, %s$ lớn hơn $0$. Hỏi đường thẳng $%s$ có vị trí như thế nào đối với $%s$ và $%s$? Khi đó số giao điểm bằng bao nhiêu?\n'
        '\\end{enumEX}'
    ) % (la, lb, lc, la, lb, la, lb, lc, lc, la, lb)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Ba đường thẳng phân biệt $%s, %s, %s$ có thể tạo ra $0, 1, 2$ hoặc $3$ giao điểm như sau:\\\\\n'
        '- $0$ giao điểm: Ba đường thẳng đôi một song song ($%s // %s // %s$).\\\\\n'
        '- $1$ giao điểm: Ba đường thẳng cùng đi qua một điểm (đồng quy).\\\\\n'
        '- $2$ giao điểm: Có đúng một cặp đường thẳng song song, đường thẳng thứ ba cắt cả hai đường thẳng song song đó.\\\\\n'
        '- $3$ giao điểm: Ba đường thẳng đôi một cắt nhau và không cùng đi qua một điểm.\\\\\n'
        '%s\n'
        '\\item Vì $%s // %s$ nên giữa $%s$ và $%s$ không có giao điểm nào. Để tổng số giao điểm lớn hơn $0$ thì đường thẳng $%s$ không thể song song với $%s$ và $%s$; khi đó $%s$ cắt cả $%s$ và $%s$ tại hai giao điểm phân biệt (vì nếu $%s$ cắt $%s, %s$ tại cùng một điểm thì $%s, %s$ sẽ có điểm chung, vô lí).\\\\\n'
        'Vậy khi đó số giao điểm của ba đường thẳng là $2$ giao điểm.\n'
        '\\end{enumEX}'
    ) % (la, lb, lc, la, lb, lc, tikz_all, la, lb, la, lb, lc, la, lb, lc, la, lb, lc, la, lb, la, lb)
    return _p4_wrap(noidungcauhoi, loigiai)
