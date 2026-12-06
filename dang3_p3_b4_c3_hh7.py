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
### CÔNG CỤ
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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang3_p3_b4_c3_hh7(self):
    # Dạng 3: Vận dụng quan hệ từ vuông góc đến song song để đếm số cặp đường thẳng
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    if dang == '1':
        kq_str = '2'
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\draw[line width=1pt] (0,0)--(5,0) node[right] {$b$};\n"
            "\\draw[line width=1pt] (0,2)--(5,2) node[right] {$c$};\n"
            "\\draw[line width=1pt] (1.2,-0.8)--(1.2,2.8) node[above] {$a$};\n"
            "\\draw[line width=1pt] (3.8,-0.8)--(3.8,2.8) node[above] {$d$};\n"
            "\\draw[line width=1pt] (1.2,0.25)--(1.45,0.25)--(1.45,0);\n"
            "\\draw[line width=1pt] (3.8,1.75)--(3.55,1.75)--(3.55,2);\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        noidungcauhoi = (
            "Trên mặt phẳng cho $4$ đường thẳng phân biệt $a, b, c, d$ biết $a \\perp b$, $b // c$ và $c \\perp d$. "
            "Trong các đường thẳng đã cho, có tất cả bao nhiêu cặp đường thẳng song song với nhau?\n%s"
            % (hinh_ve)
        )
        loigiai = (
            "Ta có $b // c$ và $a \\perp b$. Theo định lí một đường thẳng vuông góc với một trong hai đường thẳng song song thì nó cũng vuông góc với đường thẳng còn lại, suy ra $a \\perp c$.\\\\*"
            "Mặt khác, theo giả thiết ta có $d \\perp c$ và $a, d$ là hai đường thẳng phân biệt.\\\\*"
            "Theo định lí hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì chúng song song với nhau, suy ra $a // d$.\\\\*"
            "Vậy có tất cả $2$ cặp đường thẳng song song với nhau là $(b; c)$ và $(a; d)$."
        )
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    else:
        kq_str = '4'
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\draw[line width=1pt] (0,0)--(5,0) node[right] {$b$};\n"
            "\\draw[line width=1pt] (0,2)--(5,2) node[right] {$c$};\n"
            "\\draw[line width=1pt] (1.2,-0.8)--(1.2,2.8) node[above] {$a$};\n"
            "\\draw[line width=1pt] (3.8,-0.8)--(3.8,2.8) node[above] {$d$};\n"
            "\\draw[line width=1pt] (1.2,0.25)--(1.45,0.25)--(1.45,0);\n"
            "\\draw[line width=1pt] (3.8,1.75)--(3.55,1.75)--(3.55,2);\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        noidungcauhoi = (
            "Trên mặt phẳng cho $4$ đường thẳng phân biệt $a, b, c, d$ biết $a \\perp b$, $b // c$ và $c \\perp d$. "
            "Trong các đường thẳng đã cho, có tất cả bao nhiêu cặp đường thẳng vuông góc với nhau?\n%s"
            % (hinh_ve)
        )
        loigiai = (
            "Vì $b // c$ và $a \\perp b$ nên theo định lí về quan hệ giữa tính vuông góc và tính song song, ta suy ra $a \\perp c$.\\\\*"
            "Tương tự, vì $b // c$ và $d \\perp c$ nên ta suy ra $d \\perp b$.\\\\*"
            "Như vậy, có tất cả $4$ cặp đường thẳng vuông góc với nhau là: $(a; b)$, $(a; c)$, $(d; b)$ và $(d; c)$."
        )
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
