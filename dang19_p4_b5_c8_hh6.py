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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang19_p4_b5_c8_hh6(self):
    # Real-world 4: Cat goc to giay A4 (HD2 SGK) + ke them k nep gap tu dinh O
    pts = random.sample(['M', 'N', 'P', 'Q'], 4)
    pM, pN, pP, pQ = pts
    k = random.choice([2, 3])
    tot_rays = k + 2
    tot_ang = tot_rays * (tot_rays - 1) // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(4.2,0)--(4.2,2.8)--(0,2.8)--cycle;\n'
        '\\coordinate (O) at (4.2,2.8);\n'
        '\\coordinate (A) at (1.8,2.8);\n'
        '\\coordinate (B) at (4.2,0.8);\n'
        '\\draw[line width=1pt, dashed] (A)--(B);\n'
        '\\fill (O) circle (1.2pt) node[above right] {$O$};\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (B) circle (1.2pt) node[right] {$B$};\n'
        '\\fill (3.4,2.1) circle (1.2pt) node[below] {$%s$};\n'
        '\\fill (1.1,1.6) circle (1.2pt) node[left] {$%s$};\n'
        '\\fill (3.0,1.8) circle (1.2pt) node[below left] {$%s$};\n'
        '\\fill (3.0,2.8) circle (1.2pt) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pM, pN, pP, pQ)
    noidungcauhoi = (
        'Trên một tờ giấy hình chữ nhật, bạn Hoa đánh dấu bốn điểm $%s, %s, %s, %s$ rồi dùng kéo cắt rời góc đỉnh $O$ theo đường thẳng nét đứt đi qua hai điểm $A, B$ trên hai mép giấy (như hình vẽ).\\\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong bốn điểm $%s, %s, %s, %s$, điểm nào nằm trong góc $AOB$ của mảnh giấy cắt rời và điểm nào không nằm trong góc $AOB$? Giải thích.\n'
        '\\item Trên mảnh giấy tam giác $OAB$ vừa cắt rời, bạn Hoa gấp từ đỉnh $O$ tới $%d$ điểm phân biệt nằm giữa $A$ và $B$ trên mép cắt $AB$ để tạo thành $%d$ nếp gấp là các tia chung gốc $O$. Hỏi lúc này tại đỉnh $O$ có tất cả bao nhiêu góc (không kể các phần giấy bên ngoài)?\n'
        '\\end{enumEX}'
    ) % (pM, pN, pP, pQ, tikz, pM, pN, pP, pQ, k, k)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Điểm $%s$ (bên trong tam giác $OAB$) và điểm $%s$ (nằm giữa $A$ và $B$ trên đoạn cắt $AB$) đều nằm bên trong phần giới hạn bởi hai tia $OA, OB$ nên đều nằm trong góc $AOB$.\\\\\n'
        '- Điểm $%s$ nằm trên cạnh $OA$ của góc và điểm $%s$ nằm bên ngoài cạnh $OA$ (trên phần giấy còn lại) nên cả $%s$ và $%s$ đều không nằm trong góc $AOB$.\n'
        '\\item Từ đỉnh $O$ có $2$ cạnh ban đầu là $OA, OB$ cùng với $%d$ tia nếp gấp nằm giữa hai tia đó, tạo thành tổng cộng $2 + %d = %d$ (tia phân biệt chung gốc $O$, không có hai tia đối nhau).\\\\\n'
        'Vậy số góc đỉnh $O$ tạo thành là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\n'
        '\\end{enumEX}'
    ) % (pM, pP, pQ, pN, pQ, pN, k, k, tot_rays, tot_rays, tot_rays - 1, tot_ang)
    return _p4_wrap(noidungcauhoi, loigiai)
