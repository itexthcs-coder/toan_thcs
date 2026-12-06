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

def bt_dang6_p4_b2_c4_hh7(self):
    # Dạng 6: Chứng minh ba điểm thẳng hàng dựa vào tổng các góc kề
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ac_val = random.choice([4, 5, 6])
        bc_val = random.choice([5, 6, 7])
        goc_bac = random.choice([50, 55, 60, 65])
        goc_bae = 180 - goc_bac

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (4.5,0);\n'
            '\\coordinate (C) at (1.8,2.2);\n'
            '\\coordinate (D) at (1.8,-2.2);\n'
            '\\coordinate (E) at (-1.8,2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D)--(B) (A)--(E);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho hai tam giác $ABC$ và $ABD$ nằm về hai phía của đường thẳng $AB$ có $AC = AD = %s\\text{ cm}$, $BC = BD = %s\\text{ cm}$ và $\\widehat{BAC} = %s^\\circ$. Trên nửa mặt phẳng bờ $AB$ chứa điểm $C$, vẽ tia $AE$ sao cho $\\widehat{BAE} = %s^\\circ$.\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng $\\Delta ABC = \\Delta ABD$.
            \\item Tính số đo góc $\\widehat{BAD}$ và góc $\\widehat{CAD}$.
            \\item Chứng minh rằng ba điểm $E, A, D$ thẳng hàng.
            \\end{enumEX}'''
            % (ac_val, bc_val, goc_bac, goc_bae, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABC$ và $\\Delta ABD$ có:\\*
            $AC = AD = %s\\text{ cm}$ (giả thiết);\\*
            $BC = BD = %s\\text{ cm}$ (giả thiết);\\*
            $AB$ là cạnh chung.\\*
            Vậy $\\Delta ABC = \\Delta ABD$ (c.c.c).
            \\item Vì $\\Delta ABC = \\Delta ABD$ (chứng minh ở câu a) nên hai góc tương ứng bằng nhau:\\*
            $\\widehat{BAD} = \\widehat{BAC} = %s^\\circ$.\\*
            Vì hai điểm $C$ và $D$ nằm khác phía đối với đường thẳng $AB$ nên tia $AB$ nằm giữa hai tia $AC$ và $AD$, suy ra:\\*
            $\\widehat{CAD} = \\widehat{BAC} + \\widehat{BAD} = %s^\\circ + %s^\\circ = %s^\\circ$.
            \\item Ta có $\\widehat{EAC} = \\widehat{BAE} - \\widehat{BAC} = %s^\\circ - %s^\\circ = %s^\\circ$.\\*
            Khi đó: $\\widehat{EAD} = \\widehat{EAC} + \\widehat{CAD} = %s^\\circ + %s^\\circ = 180^\\circ$.\\*
            (Hoặc tính trực tiếp qua tia $AB$ nằm giữa hai tia $AE, AD$: $\\widehat{EAD} = \\widehat{BAE} + \\widehat{BAD} = %s^\\circ + %s^\\circ = 180^\\circ$).\\*
            Vậy ba điểm $E, A, D$ thẳng hàng.
            \\end{enumEX}'''
            % (ac_val, bc_val, goc_bac, goc_bac, goc_bac, 2*goc_bac, goc_bae, goc_bac, goc_bae - goc_bac, goc_bae - goc_bac, 2*goc_bac, goc_bae, goc_bac)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
