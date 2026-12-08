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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang17_p3_b5_c4_hh7(self):
    # Dạng 17: Bài toán thực tế - Thiết kế khung vì kèo mái nhà hình tam giác cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bc_len = random.choice([6, 8, 10, 12, 14, 16])
        mb_len = bc_len // 2
        md_len = mb_len // 2
        tong_len = 2 * md_len

        noidungcauhoi = (
            '''Một khung vì kèo mái nhà bằng thép có dạng tam giác cân $ABC$ ($AB = AC$), trong đó thanh giằng ngang $BC$ dài $%s\\text{ m}$. Để tăng độ chịu lực, kỹ sư hàn thêm hai thanh chống $MD$ và $ME$ từ trung điểm $M$ của thanh ngang $BC$ vuông góc lên hai mái $AB$ và $AC$ ($D \\in AB, E \\in AC$). Biết góc tạo bởi mái nhà $AB$ và thanh ngang $BC$ bằng $30^\\circ$, tính tổng chiều dài thép cần dùng để làm hai thanh chống $MD$ và $ME$ (đơn vị: $\\text{m}$).
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (B) at (-3.5,0);
\\coordinate (C) at (3.5,0);
\\coordinate (M) at (0,0);
\\coordinate (A) at (0,2.02);
\\coordinate (D) at (-0.88,1.52);
\\coordinate (E) at (0.88,1.52);
\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(D) (M)--(E);
\\fill (A) circle (1pt) node[above] {$A$};
\\fill (B) circle (1pt) node[left] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (M) circle (1pt) node[below] {$M$};
\\fill (D) circle (1pt) node[above left] {$D$};
\\fill (E) circle (1pt) node[above right] {$E$};
\\end{tikzpicture}
\\end{center}'''
            % bc_len
        )

        loigiai = (
            '''Vì $M$ là trung điểm của thanh ngang $BC$ nên $MB = MC = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ m}$.\\\\
Xét tam giác $MDB$ vuông tại $D$ có $\\widehat{B} = 30^\\circ$ nên cạnh góc vuông đối diện với góc $30^\\circ$ bằng nửa cạnh huyền: $MD = \\dfrac{MB}{2} = \\dfrac{%s}{2} = %s\\text{ m}$.\\\\
Vì tam giác $ABC$ cân tại $A$ nên $\\widehat{B} = \\widehat{C} = 30^\\circ$.\\\\
Hai tam giác vuông $MDB$ và $MEC$ có: $MB = MC$ và $\\widehat{B} = \\widehat{C}$ nên $\\Delta MDB = \\Delta MEC$ (cạnh huyền - góc nhọn), suy ra $ME = MD = %s\\text{ m}$.\\\\
Vậy tổng chiều dài thép cần dùng để làm hai thanh chống là: $MD + ME = %s + %s = %s\\text{ m}$.'''
            % (bc_len, mb_len, mb_len, md_len, md_len, md_len, md_len, tong_len)
        )

        dapan = '\\shortans[0]{$%s$}\n' % tong_len

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
