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

def bt_dang18_p4_b1_c5_ds7(self):
    # Dạng 18 (Ứng dụng thực tế): Thiết kế phương án khảo sát thực đơn bán trú
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_ban_moi_khoi = random.choice([15, 20, 25])

        noidungcauhoi = (
            '''Bếp ăn bán trú của một trường THCS (gồm $4$ khối lớp $6, 7, 8, 9$) dự định điều chỉnh thực đơn bữa trưa. Quản lí bếp ăn đề xuất chỉ phát phiếu khảo sát khẩu vị cho học sinh khối $6$ vì cho rằng các em mới chuyển cấp nên cần được ưu tiên lắng nghe ý kiến.\\\\
a) Dữ liệu thu được từ việc chỉ khảo sát học sinh khối $6$ có đảm bảo tính đại diện cho toàn bộ học sinh ăn bán trú của trường không? Vì sao?\\\\
b) Em hãy đề xuất một phương án chọn mẫu hợp lí (lấy ngẫu nhiên $%s$ học sinh ở mỗi khối) và xây dựng $2$ câu hỏi khảo sát phù hợp cho bếp ăn.'''
            % (so_ban_moi_khoi)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Việc chỉ khảo sát học sinh khối $6$ \\textbf{không đảm bảo tính đại diện} cho toàn bộ học sinh ăn bán trú của trường.\\\\
\\textit{Giải thích:} Học sinh các khối $7, 8, 9$ có độ tuổi, thể trạng, nhu cầu năng lượng và khẩu vị khác với học sinh khối $6$. Nếu bỏ qua ý kiến của ba khối lớp trên thì thực đơn mới sẽ không phù hợp với đa số học sinh trong trường.
\\item Phương án chọn mẫu và câu hỏi khảo sát:\\\\
- \\textit{Phương án chọn mẫu:} Lập danh sách học sinh đăng kí ăn bán trú theo từng khối $6, 7, 8, 9$, sau đó dùng phương pháp bốc thăm hoặc quay số ngẫu nhiên chọn ra $%s$ học sinh ở mỗi khối (tổng cộng $%s$ học sinh) để phát phiếu khảo sát.\\\\
- \\textit{Hai câu hỏi khảo sát gợi ý:}\\\\
  + Câu 1 (Dữ liệu không là số có thứ tự): \\textit{``Bạn đánh giá mức độ vừa miệng của thực đơn bán trú hiện tại như thế nào? (Rất ngon / Ngon / Bình thường / Chưa ngon)''}.\\\\
  + Câu 2 (Dữ liệu không là số không thứ tự): \\textit{``Nhóm món mặn nào bạn mong muốn được bổ sung nhiều hơn trong tuần? (Các món cá / Thịt gia cầm / Thịt lợn / Trứng và đậu phụ)''}.
\\end{enumEX}'''
            % (so_ban_moi_khoi, so_ban_moi_khoi * 4)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content
