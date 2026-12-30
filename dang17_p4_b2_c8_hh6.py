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
def bt_dang17_p4_b2_c8_hh6(self):
    case = random.choice(['nhat_thuc', 'nguyet_thuc'])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, dashed] (0.3,2.5)--(5.8,2.5);\n'
        '\\draw[line width=1pt] (0.9,2.5) circle (0.32);\n'
        '\\fill (0.9,2.5) circle (1pt) node[below=9pt] {$M$ (Mặt Trời)};\n'
        '\\draw[line width=1pt] (3.1,2.5) circle (0.14);\n'
        '\\fill (3.1,2.5) circle (1pt) node[above=5pt] {$C$ (Mặt Trăng)};\n'
        '\\draw[line width=1pt] (5.2,2.5) circle (0.22);\n'
        '\\fill (5.2,2.5) circle (1pt) node[below=7pt] {$T$ (Trái Đất)};\n'
        '\\node[left] at (0.2,2.5) {(1)};\n'
        '\\draw[line width=1pt, dashed] (0.3,0.6)--(5.8,0.6);\n'
        '\\draw[line width=1pt] (0.9,0.6) circle (0.32);\n'
        '\\fill (0.9,0.6) circle (1pt) node[below=9pt] {$M$ (Mặt Trời)};\n'
        '\\draw[line width=1pt] (3.1,0.6) circle (0.22);\n'
        '\\fill (3.1,0.6) circle (1pt) node[above=7pt] {$T$ (Trái Đất)};\n'
        '\\draw[line width=1pt] (5.2,0.6) circle (0.14);\n'
        '\\fill (5.2,0.6) circle (1pt) node[below=5pt] {$C$ (Mặt Trăng)};\n'
        '\\node[left] at (0.2,0.6) {(2)};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    if case == 'nhat_thuc':
        phenom = 'nhật thực (sơ đồ (1))'
        other_phenom = 'nguyệt thực (sơ đồ (2))'
        ans_b = 'Trong sơ đồ (1) của hiện tượng nhật thực, $C$ nằm giữa $M$ và $T$, nên $C$ và $M$ nằm cùng phía đối với $T$. Vì tàu $V$ nằm cùng phía với $C$ đối với $T$, suy ra tàu $V$ và Mặt Trời $M$ cũng nằm cùng phía đối với Trái Đất $T$ (tức là hai tia $TV$ và $TM$ trùng nhau).'
    else:
        phenom = 'nguyệt thực (sơ đồ (2))'
        other_phenom = 'nhật thực (sơ đồ (1))'
        ans_b = 'Trong sơ đồ (2) của hiện tượng nguyệt thực, $T$ nằm giữa $M$ và $C$, nên $C$ và $M$ nằm khác phía đối với $T$. Vì tàu $V$ nằm cùng phía với $C$ đối với $T$, suy ra tàu $V$ và Mặt Trời $M$ nằm khác phía đối với Trái Đất $T$ (tức là hai tia $TV$ và $TM$ là hai tia đối nhau).'
    noidungcauhoi = (
        'Quan sát hai sơ đồ (1) và (2) mô tả vị trí thẳng hàng của tâm Mặt Trời ($M$), tâm Mặt Trăng ($C$) và tâm Trái Đất ($T$) khi xảy ra hiện tượng nhật thực và nguyệt thực:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Cho biết mỗi sơ đồ (1) và (2) ứng với hiện tượng nào. Trong mỗi sơ đồ, chỉ ra điểm nằm giữa hai điểm còn lại, $1$ cặp tia đối nhau và $2$ tia trùng nhau (viết tên theo các chữ cái $M, C, T$).\n'
        '\\item Xét hiện tượng %s. Giả sử một tàu vũ trụ $V$ ($V \\ne T$) đang bay trên đường thẳng $MT$ sao cho tàu $V$ nằm cùng phía với Mặt Trăng ($C$) đối với Trái Đất ($T$). Hãy cho biết tàu $V$ và Mặt Trời ($M$) nằm cùng phía hay khác phía đối với Trái Đất ($T$)? Khi đó hai tia $TV$ và $TM$ có quan hệ gì?\n'
        '\\end{enumEX}'
    ) % (tikz, phenom)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Phân tích hai sơ đồ:\n'
        '\\begin{itemize}\n'
        '\\item Sơ đồ (1) ứng với hiện tượng nhật thực: Mặt Trăng ($C$) nằm giữa Mặt Trời ($M$) và Trái Đất ($T$). Cặp tia đối nhau là $CM$ và $CT$; hai tia trùng nhau là $MC$ và $MT$ (hoặc $TC$ và $TM$).\n'
        '\\item Sơ đồ (2) ứng với hiện tượng nguyệt thực: Trái Đất ($T$) nằm giữa Mặt Trời ($M$) và Mặt Trăng ($C$). Cặp tia đối nhau là $TM$ và $TC$; hai tia trùng nhau là $MT$ và $MC$ (hoặc $CT$ và $CM$).\n'
        '\\end{itemize}\n'
        '\\item %s\n'
        '\\end{enumEX}'
    ) % ans_b
    return _p4_wrap(noidungcauhoi, loigiai)
