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

def bt_dang4_p3_b4_c3_hh7(self):
    # Dạng 4: Kẻ đường thẳng phụ song song để tính góc ở đỉnh gấp khúc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g1 = random.randint(25, 55)
        g2 = random.randint(25, 55)
        amb = g1 + g2
        kq_str = str(amb)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2.4);\n"
            "\\coordinate (X) at (4.5,2.4);\n"
            "\\coordinate (B) at (0,0);\n"
            "\\coordinate (Y) at (4.5,0);\n"
            "\\coordinate (M) at (2.2,1.1);\n"
            "\\coordinate (Z1) at (0,1.1);\n"
            "\\coordinate (Z2) at (4.5,1.1);\n"
            "\\draw[line width=1pt] (A)--(X) node[right] {$x$};\n"
            "\\draw[line width=1pt] (B)--(Y) node[right] {$y$};\n"
            "\\draw[line width=1pt] (A)--(M)--(B);\n"
            "\\draw[line width=1pt, dashed] (Z1)--(Z2) node[right] {$z$};\n"
            "\\fill (A) circle (1pt) node[left] {$A$};\n"
            "\\fill (B) circle (1pt) node[left] {$B$};\n"
            "\\fill (M) circle (1pt) node[above right] {$M$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Cho hai tia $Ax$ và $By$ nằm trên hai đường thẳng song song và nằm cùng một phía đối với đường thẳng $AB$. "
            "Lấy điểm $M$ nằm giữa hai đường thẳng đó sao cho $\\widehat{xAM} = %s^\\circ$ và $\\widehat{yBM} = %s^\\circ$. "
            "Số đo góc $\\widehat{AMB}$ bằng bao nhiêu độ?\n%s"
            % (g1, g2, hinh_ve)
        )

        loigiai = (
            "Qua điểm $M$, kẻ tia $Mz$ nằm trong góc $\\widehat{AMB}$ và song song với tia $Ax$.\\\\*"
            "Vì $Ax // By$ và $Mz // Ax$ nên $Mz // By$.\\\\*"
            "Ta có $Mz // Ax$ nên hai góc so le trong bằng nhau: $\\widehat{AMz} = \\widehat{xAM} = %s^\\circ$.\\\\*"
            "Ta có $Mz // By$ nên hai góc so le trong bằng nhau: $\\widehat{BMz} = \\widehat{yBM} = %s^\\circ$.\\\\*"
            "Vì tia $Mz$ nằm giữa hai tia $MA$ và $MB$ nên:\\\\*"
            "$\\widehat{AMB} = \\widehat{AMz} + \\widehat{BMz} = %s^\\circ + %s^\\circ = %s^\\circ$.\\\\*"
            "Vậy số đo góc $\\widehat{AMB}$ bằng $%s^\\circ$."
            % (g1, g2, g1, g2, amb, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
